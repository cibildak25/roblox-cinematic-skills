"""Keeps one connection to Roblox Studio's built-in MCP server open and shares it with studio.py.
Listens on 127.0.0.1 only and requires the token it writes to token.txt. A list of calls runs without anybody else's
calls in between, so several agents can work at once.   python bridge.py"""
import json, os, socketserver, subprocess, sys, threading, time, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = 47123
TOKEN = uuid.uuid4().hex


class Mcp:
    def __init__(s):
        bat = os.path.join(os.environ['LOCALAPPDATA'], 'Roblox', 'mcp.bat')
        s.p = subprocess.Popen(['cmd.exe', '/c', bat], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, creationflags=0x08000000)
        s.id, s.got, s.cv, s.wl, s.ids = 100, {}, threading.Condition(), threading.Lock(), {}
        threading.Thread(target=s.read, daemon=True).start()
        s.rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'studio-team-sync', 'version': '1.0'}}, 20)
        s.send({'jsonrpc': '2.0', 'method': 'notifications/initialized'})

    def alive(s): return s.p.poll() is None

    def send(s, m):
        with s.wl: s.p.stdin.write(json.dumps(m).encode() + b'\n'); s.p.stdin.flush()

    def read(s):
        for ln in s.p.stdout:
            try: m = json.loads(ln.decode('utf-8', 'replace'))
            except ValueError: continue
            if 'method' in m:
                if 'id' in m: s.send({'jsonrpc': '2.0', 'id': m['id'], 'result': {}} if m['method'] == 'ping' else {'jsonrpc': '2.0', 'id': m['id'], 'error': {'code': -32601, 'message': 'not supported'}})
                continue
            with s.cv: s.got[m.get('id')] = m; s.cv.notify_all()
        with s.cv: s.cv.notify_all()

    def rpc(s, method, params, timeout):
        with s.cv: s.id += 1; i = s.id
        s.send({'jsonrpc': '2.0', 'id': i, 'method': method, 'params': params}); end = time.time() + timeout
        with s.cv:
            while i not in s.got:
                left = end - time.time()
                if left <= 0 or not s.alive(): return {'bridgeError': 'TIMEOUT after %ss (the call may still have run)' % timeout if s.alive() else 'the MCP process exited'}
                s.cv.wait(min(left, .5))
            return s.got.pop(i)

    def tool(s, name, args, timeout): return s.rpc('tools/call', {'name': name, 'arguments': args}, timeout)

    @staticmethod
    def text(r):
        for c in r.get('result', {}).get('content', []):
            if c.get('type') == 'text': return c['text']
        return ''

    def find(s, want, wait):
        """remembers the id of the one open Studio whose name contains `want`; returns an error text, or None"""
        end, why = time.time() + wait, 'no open Studio found'
        while True:
            try: found = json.loads(s.text(s.tool('list_roblox_studios', {}, 15)))['studios']
            except (ValueError, KeyError, TypeError): found = []
            hit = [x for x in found if want.lower() in str(x.get('name', '')).lower()]
            if len(hit) == 1: s.ids[want] = hit[0]['id']; return None
            if found: why = '%d open Studios match "%s", set "studio" in studio.json to one of: %s' % (len(hit), want, ', '.join(str(x.get('name')) for x in found))
            if time.time() >= end: return why
            time.sleep(.6)


mcp, start_lock, call_lock = None, threading.Lock(), threading.Lock()


def ensure():
    global mcp
    with start_lock:
        if mcp is None or not mcp.alive(): mcp = Mcp(); print(time.strftime('%H:%M:%S'), 'connected to the MCP server', flush=True)


def run(calls, want, timeout):
    out = []
    with call_lock:
        ensure()
        for c in calls:
            n, a = c['name'], dict(c.get('arguments') or {})
            if n != 'list_roblox_studios':
                why = None if want in mcp.ids else mcp.find(want, 15)
                if why: out.append({'bridgeError': why}); break
                a['studio_id'] = mcp.ids[want]
            r = mcp.tool(n, a, timeout); t = mcp.text(r)
            if r.get('result', {}).get('isError') and ('No Roblox Studio instances' in t or 'not connected' in t.lower()):
                mcp.ids.pop(want, None); why = mcp.find(want, 25)          # Studio was closed and opened again
                if why: out.append({'bridgeError': why}); break
                a['studio_id'] = mcp.ids[want]; r = mcp.tool(n, a, timeout)
            out.append(r)
            if 'bridgeError' in r or 'error' in r: break
    return out


class Handler(socketserver.StreamRequestHandler):
    def handle(s):
        req = json.loads(s.rfile.readline().decode('utf-8'))
        if req.get('token') != TOKEN: return
        try: out = run(req['calls'], req.get('studio') or '', int(req.get('timeout', 60)))
        except Exception as e: out = [{'bridgeError': '%s: %s' % (type(e).__name__, e)}]
        s.wfile.write(json.dumps({'results': out}).encode() + b'\n')


class Server(socketserver.ThreadingTCPServer): daemon_threads = True


if __name__ == '__main__':
    if os.name != 'nt': sys.exit('Windows only for now')
    srv = Server(('127.0.0.1', PORT), Handler)
    with open(os.path.join(HERE, 'token.txt'), 'w') as f: f.write(TOKEN)
    print('listening on 127.0.0.1:%d' % PORT, flush=True)
    srv.serve_forever()
