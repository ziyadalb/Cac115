"""Compile a lab program with debug info and record its execution with gdb.

usage: python3 tools/trace.py src/labs/NAME.cpp [global1,global2,...]
writes build/traces/NAME.json
"""
import json, os, subprocess, sys, tempfile, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def trace(src, globals_=None, stdin=''):
    name = os.path.splitext(os.path.basename(src))[0]
    work = tempfile.mkdtemp(prefix='trace_')
    exe = os.path.join(work, name)
    # compile in the work dir with the same basename so gdb's symtab matches
    local_src = os.path.join(work, os.path.basename(src))
    open(local_src, 'w', encoding='utf-8').write(open(src, encoding='utf-8').read())
    subprocess.run(['g++', '-g', '-O0', '-std=c++17', '-fno-inline', '-ftrivial-auto-var-init=pattern',
                    '-include', os.path.join(HERE, 'unbuf.h'), local_src, '-o', exe], check=True)
    if globals_ is None:
        globals_ = detect_globals(open(src, encoding='utf-8').read())
    out_json = os.path.join(ROOT, 'build', 'traces', name + '.json')
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    in_path = os.path.join(work, 'in.txt')
    open(in_path, 'w', encoding='utf-8').write(stdin)
    cfg = {'src': local_src, 'in': in_path, 'out_txt': os.path.join(work, 'out.txt'), 'json': out_json, 'globals': globals_}
    cfg_path = os.path.join(work, 'cfg.json')
    json.dump(cfg, open(cfg_path, 'w'))
    env = dict(os.environ, TRACE_CFG=cfg_path)
    r = subprocess.run(['gdb', '-q', '-batch', '-nx', '-x', os.path.join(HERE, 'trace_gdb.py'), '--args', exe],
                       env=env, capture_output=True, text=True, timeout=120)
    if not os.path.exists(out_json):
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit('trace failed: ' + name)
    # the real, untraced run, for comparison
    exe2 = os.path.join(work, name + '_plain')
    subprocess.run(['g++', '-O0', '-std=c++17', src, '-o', exe2], check=True)
    plain = subprocess.run([exe2], input=stdin, capture_output=True, text=True, timeout=10).stdout
    data = json.load(open(out_json, encoding='utf-8'))
    dedup = []
    for st in data['steps']:
        key = json.dumps({k: st[k] for k in ('line', 'frames', 'globals', 'out')}, sort_keys=True)
        if dedup and dedup[-1][0] == key and not st['ret']:
            continue
        dedup.append((key, st))
    data['steps'] = [st for _, st in dedup]
    data['plain_out'] = plain
    data['ok'] = (data['final_out'] == plain)
    json.dump(data, open(out_json, 'w'), ensure_ascii=False, indent=1)
    return data

def detect_globals(code):
    """Top-level variable declarations like `int x = 5;` or `char ch = 'A';`."""
    names, depth = [], 0
    for line in code.split('\n'):
        s = line.strip()
        if depth == 0 and re.match(r'^(int|float|double|char|bool|string)\s+[^()]*;\s*(//.*)?$', s):
            decl = s.split(None, 1)[1].rstrip(';').split('//')[0]
            for part in decl.split(','):
                n = re.match(r'\s*([A-Za-z_]\w*)', part)
                if n:
                    names.append(n.group(1))
        depth += line.count('{') - line.count('}')
    return names

if __name__ == '__main__':
    src = sys.argv[1]
    g = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    d = trace(src, g)
    print(os.path.basename(src), 'steps:', len(d['steps']), 'output matches plain run:', d['ok'])
