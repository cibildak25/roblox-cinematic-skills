"""The promise of studio.py, tested against a Studio made of a dict: nobody's work is written over.   python tests/test_studio_sync.py"""
import contextlib, io, os, sys, tempfile, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'skills', 'studio-team-sync', 'scripts'))
import studio

A, B, S = 'ReplicatedStorage/G/Shared/A', 'ReplicatedStorage/G/Shared/sub/B', 'ServerScriptService/G/Main'


class Sync(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.place = {}
        studio.ROOT = tmp.name; studio.CONF = {'root': 'game', 'areas': {'shared': 'ReplicatedStorage/G/Shared', 'server': 'ServerScriptService/G'}}
        studio.live_scripts = lambda: {p: (c, studio.mark(s)) for p, (c, s) in self.place.items()}
        studio.studio_source = lambda p, size: self.place[p][1]
        studio.push = lambda items: self.place.update({p: (c, s) for p, c, s in items})
        self.disk('shared/A.lua', 'return 1'); self.disk('shared/sub/B.lua', 'return "ığü"'); self.disk('server/Main.server.lua', 'print(1)')

    def disk(self, rel, text=None):
        p = os.path.join(studio.ROOT, 'game', *rel.split('/'))
        if text is not None: studio.write(p, text)
        elif not os.path.exists(p): return None
        with open(p, encoding='utf-8') as f: return f.read()

    def do(self, f, *a):
        out = io.StringIO()
        with contextlib.redirect_stdout(out): f(*a)
        return out.getvalue()

    def test_first_push_and_classes(self):
        self.do(studio.sync)
        self.assertEqual(self.place, {A: ('ModuleScript', 'return 1'), B: ('ModuleScript', 'return "ığü"'), S: ('Script', 'print(1)')})
        self.assertIn('pushed: nothing', self.do(studio.sync))

    def test_only_ours_is_pushed(self):
        self.do(studio.sync); self.disk('shared/A.lua', 'return 2'); self.place[B] = ('ModuleScript', 'friend')
        self.do(studio.sync)
        self.assertEqual((self.place[A][1], self.place[B][1]), ('return 2', 'friend'))

    def test_never_synced_and_different_is_held(self):
        self.place[A] = ('ModuleScript', 'friend'); out = self.do(studio.sync)
        self.assertEqual(self.place[A][1], 'friend'); self.assertIn('BOTH', out)

    def test_both_sides_kept_until_forced(self):
        self.do(studio.sync); self.disk('shared/A.lua', 'mine'); self.place[A] = ('ModuleScript', 'friend')
        for _ in range(2): self.do(studio.sync); self.assertEqual(self.place[A][1], 'friend')
        self.do(studio.take); self.assertEqual(self.disk('shared/A.lua'), 'mine')
        kept = sorted(f for _, _, fs in os.walk(studio.state('from_studio')) for f in fs); self.assertEqual(kept, ['ReplicatedStorage.G.Shared.A.lua'] * 2)
        self.do(studio.sync, [A]); self.assertEqual(self.place[A][1], 'mine')

    def test_deleted_in_studio_stays_deleted(self):
        self.do(studio.sync); del self.place[A]; self.assertIn('deleted in Studio', self.do(studio.sync)); self.assertNotIn(A, self.place)

    def test_take_brings_changed_and_new(self):
        self.do(studio.sync); self.place[A] = ('ModuleScript', 'friend'); self.place['ServerScriptService/G/x/New'] = ('LocalScript', 'new')
        self.do(studio.take)
        self.assertEqual((self.disk('shared/A.lua'), self.disk('server/x/New.client.lua')), ('friend', 'new'))
        self.assertIn('pushed: nothing', self.do(studio.sync))

    def test_take_follows_a_new_class(self):
        self.do(studio.sync); self.place[S] = ('LocalScript', 'print(1)'); self.do(studio.take)
        self.assertIsNone(self.disk('server/Main.server.lua')); self.assertEqual(self.disk('server/Main.client.lua'), 'print(1)')

    def test_force_needs_a_held_path(self):
        self.do(studio.sync)
        with self.assertRaises(SystemExit): self.do(studio.sync, ['ReplicatedStorage/G/Shared/Nope'])

    def test_names_cannot_leave_the_folder(self):
        self.assertIsNone(studio.file_for('ServerScriptService/G/../../evil', 'Script')); self.assertIsNone(studio.file_for('Workspace/A', 'Script'))

    def test_long_strings(self):
        for s in ('a]=]b', 'ends with ]=', ']==]]=]'):
            t = studio.longstr(s); eq = t[1:t.index('[', 1)]; self.assertEqual(t.index(']' + eq + ']'), len(t) - len(eq) - 2)


if __name__ == '__main__': unittest.main()
