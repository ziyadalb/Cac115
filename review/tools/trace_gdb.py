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
gdb.execute('skip -rfu ::~')

def main_end():
    start = next((i for i, t in enumerate(src_lines) if re.match(r'\s*int\s+main\s*\(', t)), None)
    if start is None:
        return None
    depth, opened = 0, False
    for i in range(start, len(src_lines)):
        depth += src_lines[i].count('{') - src_lines[i].count('}')
        opened = opened or '{' in src_lines[i]
        if opened and depth == 0:
            return i + 1
    return None
MAIN_END = main_end()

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

def is_obj_type(t):
    return t.code == gdb.TYPE_CODE_STRUCT and 'basic_string' not in str(t) and not str(t).startswith('std::')

def type_name(t):
    return str(t.name or t.tag or t)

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
        addr = int(v.address) if v.address is not None else None
        if is_obj_type(et):
            return {'k': 'objarr', 't': type_name(et), 'items': [fmt_value(v[i], arrays_by_addr) for i in range(lo, hi + 1)], 'addr': addr}
        if 'basic_string' in str(et):
            return {'k': 'array', 'items': [fmt_value(v[i], arrays_by_addr).get('v') for i in range(lo, hi + 1)], 'addr': addr}
        return {'k': 'array', 'items': [fmt_scalar(v[i], et)['v'] for i in range(lo, hi + 1)], 'addr': addr}
    if is_obj_type(t):
        fields = []
        for f in t.fields():
            if f.is_base_class or not f.name or getattr(f, 'artificial', False) or not hasattr(f, 'bitpos'):
                continue
            try:
                fv = v[f.name]
            except Exception:
                continue
            item = fmt_value(fv, arrays_by_addr)
            if item.get('k') == 'string' and item.get('v') is None:
                item['v'] = ''
            item['name'] = f.name
            fields.append(item)
        return {'k': 'obj', 't': type_name(t), 'fields': fields, 'addr': int(v.address) if v.address is not None else None}
    if t.code == gdb.TYPE_CODE_PTR:
        a = int(v)
        ref = arrays_by_addr.get(a)
        return {'k': 'ref', 'to': ref}
    return fmt_scalar(v, t)

BORN = set()          # (instance id, line) whose declarations have completed
SEEN_OBJ = set()      # (instance id, name) of objects whose construction has started
def frame_vars(fr, line, arrays_by_addr, inst, newest, building=()):
    out, seen = [], set()
    try:
        block = fr.block()
    except RuntimeError:
        return out
    while block is not None:
        for sym in block:
            if not (sym.is_argument or sym.is_variable) or sym.name in seen:
                continue
            if not sym.is_argument and sym.line > line:
                continue
            try:
                val = sym.value(fr)
            except Exception:
                continue
            if not sym.is_argument and sym.line == line and (inst, line) not in BORN:
                vt = val.type.strip_typedefs()
                obj_like = is_obj_type(vt) or (vt.code == gdb.TYPE_CODE_ARRAY and is_obj_type(vt.target().strip_typedefs()))
                if not obj_like:
                    continue
                if (inst, sym.name) not in SEEN_OBJ:
                    try:
                        lo = int(val.address); hi = lo + val.type.sizeof
                    except Exception:
                        continue
                    if newest or not any(lo <= a < hi for a in building):
                        continue
                SEEN_OBJ.add((inst, sym.name))
            seen.add(sym.name)
            try:
                if sym.name == 'this':
                    a = int(val)
                    item = {'k': 'ref', 'to': arrays_by_addr.get(('e', a)) or arrays_by_addr.get(a)}
                else:
                    item = fmt_value(val, arrays_by_addr)
            except Exception:
                continue
            item['name'] = sym.name
            item['param'] = bool(sym.is_argument)
            if sym.is_argument and sym.name != 'this':
                item['ty'] = 'string' if 'basic_string' in str(val.type) or str(val.type) in ('std::string', 'string') else str(val.type)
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
                    if v.address is None:
                        continue
                    if t.code == gdb.TYPE_CODE_ARRAY:
                        m.setdefault(int(v.address), fname + '.' + sym.name)
                        et = t.target().strip_typedefs()
                        if is_obj_type(et):
                            lo, hi = t.range()
                            for i in range(lo, hi + 1):
                                m.setdefault(('e', int(v[i].address)), '%s.%s[%d]' % (fname, sym.name, i))
                    elif is_obj_type(t):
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
            frames_raw.append((re.sub(r'\[abi:\w+\]', '', nm.split('(')[0]), fr, fr.find_sal().line))
        fr = fr.older()
    frames_raw.reverse()            # outermost (main) first
    arrays = collect_arrays(frames_raw)
    while len(STACK) < len(frames_raw):
        NEXT_ID[0] += 1
        STACK.append(NEXT_ID[0])
    while len(STACK) > len(frames_raw):
        STACK.pop()
    building = []
    for fname, fr, line in frames_raw:
        parts = fname.split('::')
        if len(parts) >= 2 and parts[-1] == parts[-2]:
            try:
                building.append(int(fr.read_var('this')))
            except Exception:
                pass
    frames = []
    for idx, ((fname, fr, line), inst) in enumerate(zip(frames_raw, STACK)):
        frames.append({'fn': fname, 'inst': inst, 'line': line, 'vars': frame_vars(fr, line, arrays, inst, idx == len(frames_raw) - 1, building)})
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
gdb.execute('run < %s > %s' % (CFG['in'], OUT))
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
    try:
        cur = fr.find_sal().line
        txt = src_lines[cur - 1].strip() if cur and cur <= len(src_lines) else ''
    except Exception:
        txt = ''
    if re.match(r'^(class|struct)\b', txt) and fr.older() is not None:
        try:
            gdb.execute('finish', to_string=True)
            f2 = gdb.selected_frame()
            if f2.find_sal().pc != f2.pc():      # still inside the calling line: finish it
                gdb.execute('step', to_string=True)
            continue
        except gdb.error:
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
    if len(snap['frames']) == 1 and newest['line'] == MAIN_END:
        break
    try:
        gdb.execute('step', to_string=True)
    except gdb.error:
        break
# arrays of objects are destroyed by code that carries their declaration's line:
# drop those jumps back just before main's closing brace
DECL = re.compile(r'^\s*[A-Za-z_][\w:<>]*\s+[A-Za-z_]\w*\s*(\[|\(|,|;)')
while (len(steps) >= 3 and len(steps[-1]['frames']) == 1 and steps[-1]['line'] == MAIN_END
       and len(steps[-2]['frames']) == 1 and steps[-2]['line'] < steps[-3]['frames'][0]['line']
       and DECL.match(src_lines[steps[-2]['line'] - 1]) and not steps[-2]['ret']):
    steps.pop(-2)
# let the program finish so all output is flushed
try:
    gdb.execute('continue', to_string=True)
except gdb.error:
    pass
final_out = open(OUT, encoding='utf-8', errors='replace').read()
json.dump({'steps': steps, 'final_out': final_out}, open(CFG['json'], 'w'), ensure_ascii=False, indent=1)
