"""Keeps Luau files on disk and a Roblox Studio place in step, and never writes over what somebody else changed.
Needs bridge.py running and a studio.json in the project (see studio.example.json).

  studio.py look                      reads only: what changed in Studio since the last look
  studio.py take                      their scripts to disk (old files are kept in .studio/from_studio)
  studio.py sync [--force PATH ...]   push the scripts that only you changed; --force also pushes the named ones
  studio.py luau FILE | -e CODE       [--dm Edit|Client|Server] [--timeout 60]
  studio.py shot OUT.jpg              [--dm Edit|Client] [--cam x,y,z,lookx,looky,lookz]
  studio.py play | stop | state | log
"""
import base64, json, os, socket, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = 47123
CONF, ROOT = {}, ''


def load_project():
    global CONF, ROOT
    d = os.getcwd()
    while not os.path.exists(os.path.join(d, 'studio.json')):
        up = os.path.dirname(d)
        if up == d: sys.exit('no studio.json here or above. Copy studio.example.json to your project as studio.json')
        d = up
    ROOT = d
    with open(os.path.join(d, 'studio.json'), encoding='utf-8-sig') as f: CONF = json.load(f)
    if not CONF.get('areas') or any(len(p.split('/')) < 2 for p in CONF['areas'].values()): sys.exit('studio.json: every area must point to a folder inside a service, like ReplicatedStorage/MyGame')


# ------------------------------------------------------------------ talking to the bridge
def ask(calls, timeout=60):
    try:
        with open(os.path.join(HERE, 'token.txt'), encoding='utf-8') as f: token = f.read().strip()
        s = socket.create_connection(('127.0.0.1', PORT), 10)
    except OSError: sys.exit('the bridge is not running: python ' + os.path.join(HERE, 'bridge.py'))
    with s:
        s.settimeout(timeout * len(calls) + 900)                    # other agents may be ahead in the queue
        s.sendall((json.dumps({'token': token, 'studio': CONF.get('studio', ''), 'calls': calls, 'timeout': timeout}) + '\n').encode())
        buf = bytearray()
        while not buf.endswith(b'\n'):
            d = s.recv(1 << 20)
            if not d: sys.exit('the bridge closed the connection (was it restarted? try again)')
            buf += d
    return json.loads(buf.decode('utf-8'))['results']


def show(results, img=None):
    ok, texts = True, []
    for r in results:
        if 'bridgeError' in r or 'error' in r: texts.append('ERROR: ' + str(r.get('bridgeError') or r.get('error'))); ok = False; continue
        if r['result'].get('isError'): ok = False
        for c in r['result'].get('content', []):
            if c['type'] == 'text': texts.append(c['text'])
            elif c['type'] == 'image' and img:
                with open(img, 'wb') as f: f.write(base64.b64decode(c['data']))
                texts.append('image -> ' + img)
    return ok, '\n'.join(texts)


def call(name, args=None, timeout=60, img=None):
    ok, t = show(ask([{'name': name, 'arguments': args or {}}], timeout), img)
    if not ok: sys.exit('FAILED: ' + t)
    return t


def run_luau(code, dm='Edit', timeout=60): return call('execute_luau', {'code': code, 'datamodel_type': dm}, timeout)


def q(s): return json.dumps(s, ensure_ascii=False)                  # a Luau string (\uXXXX is not valid there)


def longstr(s):
    k = 1
    while ']' + '=' * k + ']' in s or s.endswith(']' + '=' * k): k += 1
    return f'[{"=" * k}[\n{s}]{"=" * k}]'


# ------------------------------------------------------------------ scripts on disk and in Studio
def local_scripts():
    """{instance path: (class, source)}"""
    out = {}
    for area, base in CONF['areas'].items():
        top = os.path.join(ROOT, CONF.get('root', 'game'), area)
        for d, _, fs in os.walk(top):
            for f in fs:
                n, ext = os.path.splitext(f)
                if ext not in ('.lua', '.luau'): continue
                cls = 'ModuleScript'
                if n.endswith('.server'): n, cls = n[:-7], 'Script'
                elif n.endswith('.client'): n, cls = n[:-7], 'LocalScript'
                rel = os.path.relpath(d, top).replace(os.sep, '/')
                with open(os.path.join(d, f), encoding='utf-8-sig') as h: src = h.read()
                p = '/'.join([base] + ([] if rel == '.' else [rel]) + [n])
                if p in out: sys.exit('two files for one script: ' + p)
                out[p] = (cls, src)
    return out


def file_for(p, cls):
    for area, base in sorted(CONF['areas'].items(), key=lambda x: -len(x[1])):
        if p.startswith(base + '/'):
            rel = p[len(base) + 1:].split('/')
            if any(x in ('', '.', '..') or set(x) & set('\\:*?"<>|') for x in rel): return None    # a name that is no file name
            stem = os.path.join(ROOT, CONF.get('root', 'game'), area, *rel) + {'Script': '.server', 'LocalScript': '.client'}.get(cls, '')
            return stem + ('.luau' if os.path.exists(stem + '.luau') else '.lua')
    return None


def mark(s):
    b, h = s.encode(), 0
    for x in b: h = (h * 31 + x) % 1000000007
    return [len(b), h]


LIST = '''
local out = {}
for _, b in {%s} do
	local o = game
	for part in string.gmatch(b, "[^/]+") do o = o and (o == game and game:GetService(part) or o:FindFirstChild(part)) end
	if o then for _, d in o:GetDescendants() do if d:IsA("LuaSourceContainer") then
		local p, up = d.Name, d.Parent
		while up and up ~= o do p = up.Name .. "/" .. p up = up.Parent end
		local s = d.Source local h = 0 for i = 1, #s do h = (h * 31 + s:byte(i)) %% 1000000007 end
		table.insert(out, b .. "/" .. p .. "|" .. d.ClassName .. "|" .. #s .. "|" .. h)
	end end end
end
return "scripts\\n" .. table.concat(out, "\\n")'''

PUSH = '''
local SES = game:GetService("ScriptEditorService")
local n = 0
for _, f in {%s} do
	local parts = string.split(f[1], "/")
	local o = game:GetService(parts[1])
	for i = 2, #parts - 1 do
		local c = o:FindFirstChild(parts[i])
		if not c then c = Instance.new("Folder") c.Name = parts[i] c.Parent = o end
		o = c
	end
	local s = o:FindFirstChild(parts[#parts])
	if s and s.ClassName ~= f[2] then
		if not (s:IsA("Folder") or s:IsA("LuaSourceContainer")) then return "STOPPED: " .. f[1] .. " is a " .. s.ClassName .. " in Studio" end
		local m = Instance.new(f[2]) m.Name = s.Name
		for _, k in s:GetChildren() do k.Parent = m end
		s:Destroy() m.Parent = o s = m
	end
	if not s then s = Instance.new(f[2]) s.Name = parts[#parts] s.Source = f[3] s.Parent = o
	else local ok = pcall(function() SES:UpdateSourceAsync(s, function() return f[3] end) end) if not ok or s.Source ~= f[3] then s.Source = f[3] end end
	if s.Source ~= f[3] then return "MISMATCH " .. f[1] end
	n += 1
end
return "pushed " .. n'''


def live_scripts():
    """{instance path: (class, [length, hash])}"""
    t = run_luau(LIST % ','.join(q(b) for b in CONF['areas'].values()), timeout=120).splitlines(); out = {}
    if not t or t[0].strip() != 'scripts': sys.exit('Studio gave no list of scripts: ' + '\n'.join(t)[:300])
    for ln in t[1:]:
        a = ln.rsplit('|', 3)
        if len(a) != 4: continue
        if a[0] in out: print('WARNING: two scripts in Studio have the same path, only one is seen:', a[0])
        out[a[0]] = (a[1], [int(a[2]), int(a[3])])
    return out


def studio_source(p, size):
    """as hex, piece by piece: nothing is changed or cut on the way"""
    seg = p.split('/'); where = 'game:GetService(%s)' % q(seg[0]) + ''.join(':FindFirstChild(%s)' % q(x) for x in seg[1:]); got = b''
    while len(got) < size:
        t = run_luau('local s = string.sub(%s.Source, %d, %d) return "=" .. (string.gsub(s, ".", function(c) return string.format("%%02x", string.byte(c)) end))' % (where, len(got) + 1, len(got) + 12000))
        part = bytes.fromhex(t.strip().lstrip('='))
        if not part: break
        got += part
    return got.decode('utf-8')


def push(items):
    chunk, size = [], 0
    def flush():
        if not chunk: return
        r = run_luau(PUSH % ',\n'.join('{%s,%s,%s}' % (q(p), q(c), longstr(s)) for p, c, s in chunk), timeout=120)
        if not r.startswith('pushed'): sys.exit(r)
    for x in items:
        chunk.append(x); size += len(x[2])
        if size > 150000: flush(); chunk, size = [], 0
    flush()


# ------------------------------------------------------------------ who changed what
def state(name): return os.path.join(ROOT, '.studio', name)


def read_state(name):
    if not os.path.exists(state(name)): return {}
    with open(state(name), encoding='utf-8') as f: return json.load(f)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f: f.write(text)


def compare():
    """theirs: changed in Studio since the last sync. ours: changed on disk. both: needs a merge (also: never synced).
    new / gone: came or went in Studio. same: equal on both sides"""
    loc, live, last = local_scripts(), live_scripts(), read_state('sync.json'); r = {k: [] for k in ('theirs', 'ours', 'both', 'new', 'gone', 'same')}
    for p, (cls, src) in sorted(loc.items()):
        me = [cls, *mark(src)]
        if p not in live: r['gone' if p in last else 'ours'].append(p); continue
        it = [live[p][0], *live[p][1]]
        if it == me: r['same'].append(p); continue
        a, b = it != last.get(p), me != last.get(p); r['both' if a and b else 'theirs' if a else 'ours'].append(p)
    r['new'] = sorted(p for p in live if p not in loc)
    return r, loc, live, last


def sync(force=()):
    r, loc, live, last = compare()
    held = {p for k in ('theirs', 'both', 'gone') for p in r[k]}; wrong = [p for p in force if p not in held]
    if wrong: sys.exit('--force needs full paths of scripts that were held back. Not one of them: ' + ', '.join(wrong))
    todo = r['ours'] + list(force)
    push([(p, *loc[p]) for p in sorted(todo)])                       # a parent is always pushed before its children
    for p in r['same'] + todo: last[p] = [loc[p][0], *mark(loc[p][1])]
    write(state('sync.json'), json.dumps(last, indent=1, sort_keys=True))
    print('pushed:', ', '.join(todo) or 'nothing')
    for k, why in (('theirs', 'changed in Studio, run take'), ('both', 'changed on BOTH sides, run take and merge'), ('gone', 'deleted in Studio'), ('new', 'only in Studio, run take')):
        left = [p for p in r[k] if p not in force]
        if left: print('NOT PUSHED,' if k != 'new' else 'NOTE,', why + ':', ', '.join(left))


def take():
    r, loc, live, last = compare(); keep = state(os.path.join('from_studio', time.strftime('%Y%m%d_%H%M%S'))); done = []
    for p in r['theirs'] + r['new'] + r['both']:
        cls, want = live[p]; src = studio_source(p, want[0]); name = p.replace('/', '.') + '.lua'; f = file_for(p, cls)
        if mark(src) != want: print('NOT TAKEN, it changed or broke on the way, try again:', p); continue
        if not f: print('NOT TAKEN, the name cannot be a file name:', p); continue
        if p in r['both']:
            write(os.path.join(keep, 'studio', name), src); write(os.path.join(keep, 'ours', name), loc[p][1])
            print('MERGE BY HAND, both versions are in %s: %s' % (keep, p)); continue
        if p in loc:
            write(os.path.join(keep, 'before', name), loc[p][1]); old = file_for(p, loc[p][0])
            if old != f: os.remove(old)                              # its class changed, so the file name does too. A copy is in `before`
        write(f, src); last[p] = [cls, *want]; done.append(p)
    write(state('sync.json'), json.dumps(last, indent=1, sort_keys=True)); print('taken from Studio:', ', '.join(done) or 'nothing')


SHAPE = '''
local out = {}
local function put(path, o, deep) out[#out + 1] = path .. "|" .. o.ClassName .. "|" .. #o:GetDescendants() if deep > 0 then for _, c in o:GetChildren() do put(path .. "/" .. c.Name, c, deep - 1) end end end
for _, s in {"Workspace", "ReplicatedStorage", "ServerStorage", "ServerScriptService", "StarterGui", "StarterPlayer", "StarterPack", "ReplicatedFirst", "Lighting", "SoundService"} do put(s, game:GetService(s), s == "Workspace" and 1 or 2) end
local who = {} for _, p in game:GetService("Players"):GetPlayers() do who[#who + 1] = p.Name end
return "who|" .. table.concat(who, ", ") .. "|0\\n" .. table.concat(out, "\\n")'''


def look():
    r, _, _, _ = compare(); names = lambda k: ', '.join(r[k]) or '-'
    print('changed in Studio by somebody else:', names('theirs')); print('new in Studio:', names('new')); print('deleted in Studio:', names('gone'))
    print('changed on disk, not in Studio yet:', names('ours')); print('changed on BOTH sides:', names('both'))
    now, who = {}, ''
    for ln in run_luau(SHAPE, timeout=120).splitlines():
        a = ln.rsplit('|', 2)
        if len(a) != 3: continue
        if a[0].startswith('who'): who = a[1]
        else: now.setdefault(a[0], []).append([a[1], int(a[2])])
    old = read_state('look.json'); print('in the place now:', who or '-')
    if old:
        diff = [k for k in sorted(set(now) | set(old['shape'])) if now.get(k) != old['shape'].get(k)]; count = lambda x: sum(n for _, n in x)
        print('objects since the last look (%s):' % old['at'], '' if diff else 'nothing')
        for k in diff[:40]:
            a, b = old['shape'].get(k), now.get(k); print('  new     ' + k if not a else '  gone    ' + k if not b else '  changed %s: %d -> %d objects inside' % (k, count(a), count(b)))
        if len(diff) > 40: print('  and %d more' % (len(diff) - 40))
    write(state('look.json'), json.dumps({'at': time.strftime('%Y-%m-%d %H:%M'), 'shape': now}))
    if r['theirs'] or r['new'] or r['both']: print('NEXT: take')


# ------------------------------------------------------------------ command line
def opt(a, name, default=None):
    if name not in a: return default
    i = a.index(name)
    if i + 1 >= len(a): sys.exit(name + ' needs a value')
    v = a[i + 1]; del a[i:i + 2]; return v


def main(a):
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if not a or a[0] in ('-h', '--help'): print(__doc__); return
    cmd, a = a[0], a[1:]; load_project()
    dm, timeout, cam = opt(a, '--dm', 'Edit'), int(opt(a, '--timeout', 60)), opt(a, '--cam')
    if cmd == 'look': look()
    elif cmd == 'take': take()
    elif cmd == 'sync' and (not a or a[0] == '--force' and len(a) > 1): sync(a[1:])
    elif cmd == 'luau' and len(a) == 2 and a[0] == '-e': print(run_luau(a[1], dm, timeout))
    elif cmd == 'luau' and len(a) == 1:
        with open(a[0], encoding='utf-8-sig') as f: code = f.read()
        print(run_luau(code, dm, timeout))
    elif cmd == 'shot' and len(a) == 1:
        args = {'capture_id': 'c%d' % int(time.time() * 1000), 'datamodel_type': dm}
        if cam: v = [float(x) for x in cam.split(',')]; args['camera_position'], args['look_at_position'] = v[:3], v[3:]
        print(call('screen_capture', args, timeout, a[0]))
    elif cmd in ('play', 'stop'): print(call('start_stop_play', {'is_start': cmd == 'play'}, 90))
    elif cmd == 'state': print(call('get_studio_state'))
    elif cmd == 'log': print(call('get_console_output'))
    else: sys.exit(__doc__)


if __name__ == '__main__': main(sys.argv[1:])
