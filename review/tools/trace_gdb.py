# Runs inside gdb (gdb -batch -x trace_gdb.py). Steps a program line by line and
# writes every stop (frames, variables, output so far, returned values) to JSON.
import gdb, json, os, re

CFG = json.load(open(os.environ['TRACE_CFG']))
SRC = os.path.basename(CFG['src'])
OUT = CFG['out_txt']
GLOBALS = CFG.get('globals', [])
MAX_STEPS = CFG.get('max_steps', 400)
src_lines = open(CFG['src'], encoding='utf-8').read().split('\n')

gdb.execute('set pagination off')
gdb.execute('set confirm off')
gdb.execute('set print pretty off')
for depth in range(1, 7):
    gdb.execute('skip -gfi /usr/include' + '/*' * depth)
    gdb.execute('skip -gfi /usr/lib' + '/*' * depth)
gdb.execute('skip -rfu ^std::')
gdb.execute('skip -rfu ^__gnu_cxx::')
gdb.execute('skip -rfu ^operator')

PAT_I = -16843010          # 0xFEFEFEFE: -ftrivial-auto-var-init=pattern

def is_user_frame(fr):
    try:
        sal = fr.find_sal()
        return sal.symtab is not None and os.path.basename(sal.symtab.filename) == SRC
    except Exception:
        return False

def fmt_scalar(v, t):
    code = t.code
    if code == gdb.TYPE_CODE_BOOL:
        return {'k': 'bool', 'v': 'true' if bool(v) else 'false'}
    if code == gdb.TYPE_CODE_INT and t.sizeof == 1:
        n = int(v) & 0xff
        if n == 0xfe:
            return {'k': 'char', 'v': None}
        return {'k': 'char', 'v': chr(n)}
    if code in (gdb.TYPE_CODE_INT, gdb.TYPE_CODE_ENUM):
        n = int(v)
        if n == PAT_I:
            return {'k': 'int', 'v': None}
        return {'k': 'int', 'v': str(n)}
    if code == gdb.TYPE_CODE_FLT:
        f = float(v)
        if f != f or abs(f) > 1e30:
            return {'k': 'float', 'v': None}
        s = '%g' % f
        return {'k': 'float', 'v': s}
    return {'k': 'other', 'v': str(v)}

def fmt_value(v, arrays_by_addr):
    t = v.type.strip_typedefs()
    if t.code == gdb.TYPE_CODE_REF:
        v = v.referenced_value(); t = v.type.strip_typedefs()
    name = str(t)
    if 'basic_string' in name or name == 'std::string':
        try:
            n = int(v['_M_string_length'])
            s = v['_M_dataplus']['_M_p'].string(length=n)
            return {'k': 'string', 'v': s}
        except Exception:
            return {'k': 'string', 'v': None}
    if t.code == gdb.TYPE_CODE_ARRAY:
        lo, hi = t.range()
        et = t.target().strip_typedefs()
        return {'k': 'array', 'items': [fmt_scalar(v[i], et)['v'] for i in range(lo, hi + 1)],
                'addr': int(v.address) if v.address is not None else None}
    if t.code == gdb.TYPE_CODE_PTR:
        a = int(v)
        ref = arrays_by_addr.get(a)
        return {'k': 'ref', 'to': ref}
    return fmt_scalar(v, t)

BORN = set()          # (instance id, line) whose declarations have completed
def frame_vars(fr, line, arrays_by_addr, inst):
    out, seen = [], set()
    try:
        block = fr.block()
    except RuntimeError:
        return out
    while block is not None:
        for sym in block:
            if not (sym.is_argument or sym.is_variable) or sym.name in seen:
                continue
            if not sym.is_argument:
                if sym.line > line:
                    continue
                if sym.line == line and (inst, line) not in BORN:
                    continue
            seen.add(sym.name)
            try:
                val = sym.value(fr)
            except Exception:
                continue
            item = fmt_value(val, arrays_by_addr)
            item['name'] = sym.name
            item['param'] = bool(sym.is_argument)
            item['decl'] = sym.line
            out.append(item)
        if block.function is not None:
            break
        block = block.superblock
    out.sort(key=lambda d: (not d['param'], d['decl']))
    return out

def collect_arrays(frames_raw):
    m = {}
    for fname, fr, line in frames_raw:
        try:
            block = fr.block()
        except RuntimeError:
            continue
        while block is not None:
            for sym in block:
                if (sym.is_variable or sym.is_argument):
                    try:
                        v = sym.value(fr)
                    except Exception:
                        continue
                    t = v.type.strip_typedefs()
                    if t.code == gdb.TYPE_CODE_ARRAY and v.address is not None:
                        m.setdefault(int(v.address), fname + '.' + sym.name)
            if block.function is not None:
                break
            block = block.superblock
    for g in GLOBALS:
        try:
            v = gdb.parse_and_eval('::' + g)
            if v.type.strip_typedefs().code == gdb.TYPE_CODE_ARRAY:
                m.setdefault(int(v.address), 'global.' + g)
        except Exception:
            pass
    return m

def iter_frames(fr):
    while fr is not None:
        yield fr
        fr = fr.older()

def snapshot():
    frames_raw = []
    fr = gdb.newest_frame()
    while fr is not None:
        if is_user_frame(fr):
            nm = fr.function().name if fr.function() else '?'
            frames_raw.append((nm.split('(')[0], fr, fr.find_sal().line))
        fr = fr.older()
    frames_raw.reverse()            # outermost (main) first
    arrays = collect_arrays(frames_raw)
    while len(STACK) < len(frames_raw):
        NEXT_ID[0] += 1
        STACK.append(NEXT_ID[0])
    while len(STACK) > len(frames_raw):
        STACK.pop()
    frames = []
    for (fname, fr, line), inst in zip(frames_raw, STACK):
        frames.append({'fn': fname, 'inst': inst, 'line': line, 'vars': frame_vars(fr, line, arrays, inst)})
    gl = []
    for g in GLOBALS:
        try:
            v = gdb.parse_and_eval('::' + g)
            item = fmt_value(v, arrays); item['name'] = g
            gl.append(item)
        except Exception as e:
            gl.append({'name': g, 'k': 'err', 'v': str(e)})
    try:
        out = open(OUT, encoding='utf-8', errors='replace').read()
    except Exception:
        out = ''
    return {'line': frames[-1]['line'] if frames else None, 'frames': frames, 'globals': gl, 'out': out}

returns = []
STACK = []            # instance ids, outermost first
NEXT_ID = [0]
class RetBP(gdb.FinishBreakpoint):
    def __init__(self, frame, fname):
        super().__init__(frame, internal=True)
        self.fname = fname
    def stop(self):
        rv = self.return_value
        returns.append({'fn': self.fname, 'value': fmt_value(rv, {}) if rv is not None else None})
        if STACK:
            STACK.pop()
        return False
    def out_of_scope(self):
        pass

gdb.execute('break main')
gdb.execute('run > ' + OUT)
steps = []
watched = set()
last_newest = None
done = False
for _ in range(MAX_STEPS):
    try:
        fr = gdb.selected_frame()
    except gdb.error:
        break
    climb = 0
    while not is_user_frame(fr):
        climb += 1
        if climb > 20 or fr.older() is None or not any(is_user_frame(f) for f in iter_frames(fr)):
            done = True
            break
        try:
            gdb.execute('finish', to_string=True)
            fr = gdb.selected_frame()
        except gdb.error:
            done = True
            break
    if done:
        break
    snap = snapshot()
    newest = snap['frames'][-1]
    key = (newest['inst'], newest['line'])
    if last_newest is not None and last_newest[0] == newest['inst'] and last_newest[1] != newest['line']:
        BORN.add(last_newest)
    if last_newest is not None and last_newest != key:
        snap = snapshot() if last_newest in BORN and last_newest[1] == newest['line'] else snap
    last_newest = key
    if newest['inst'] not in watched and len(snap['frames']) > 1:
        watched.add(newest['inst'])
        try:
            RetBP(gdb.newest_frame(), newest['fn'])
        except Exception:
            pass
    snap['ret'] = returns[:]
    returns.clear()
    steps.append(snap)
    try:
        gdb.execute('step', to_string=True)
    except gdb.error:
        break
# let the program finish so all output is flushed
try:
    gdb.execute('continue', to_string=True)
except gdb.error:
    pass
final_out = open(OUT, encoding='utf-8', errors='replace').read()
json.dump({'steps': steps, 'final_out': final_out}, open(CFG['json'], 'w'), ensure_ascii=False, indent=1)
