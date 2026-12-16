"""Exact checks for the growing post, including the two meanings of a lap."""

from copy import deepcopy
from itertools import permutations
from unittest import TestCase

from swirl.dido import home_gaps
from growth.laps import (LENGTHS, MAP, follow, gate_step, home_lamp, journey,
                         omit_squares, period, streaks, three_points)
from growth.launch import crossed, signed_interval
from growth.post import PORTS, Post, advance
from growth.winding import ZERO, audit, penny, winding


class PostTests(TestCase):
    def test_launch_changes_only_one_transposition(self):
        self.assertLess(signed_interval(1)[1], 0)
        self.assertGreater(signed_interval(-1)[0], 0)
        with self.assertRaises(ValueError):
            crossed(0)
        p, q = Post(), Post(sigma=-1)
        self.assertEqual(p.letters, q.letters)
        self.assertEqual(p.xyz, q.xyz)
        a, b = p.switch
        self.assertTrue(p.letters[a] and not p.letters[b])
        q.routes[a], q.routes[b] = q.routes[b], q.routes[a]
        self.assertEqual(p.routes, q.routes)

    def test_one_gate_exhaustive_four_ports(self):
        for perm in permutations(range(4)):
            for mask in range(16):
                routes = list(perm) + list(range(4, PORTS))
                letters = [(i+1) if mask & (1 << i) else 0 for i in range(PORTS)]
                old = routes.copy()
                moved, changes = advance(routes, letters, 1)
                hits = [i for i, tag in enumerate(letters) if tag]
                expected = old.copy()
                if len(hits) == 2:
                    i, j = hits
                    expected[i], expected[j] = old[j], old[i]
                self.assertEqual(changes, len(hits) == 2)
                self.assertEqual(routes, expected)
                self.assertEqual([moved[j] for j in old], letters)
                self.assertEqual(advance(routes, moved, 1, reverse=True), (letters, changes))
                self.assertEqual(routes, old)

    def test_permutation_and_rewind(self):
        for kwargs in ({}, dict(weave=True), dict(equal=True), dict(frozen=True),
                       dict(sigma=-1), dict(chain=True)):
            p = Post(seed=0xffffffff, **kwargs)
            before = p.routes[:], p.letters[:]
            forward = [p.step() for _ in range(37)]
            self.assertEqual(sorted(p.routes), list(range(len(p.routes))))
            self.assertEqual(sorted(filter(bool, p.letters)), list(range(1, 6*p.volume+1)))
            self.assertEqual(sum(p.counts()), 6*p.volume)
            self.assertEqual(p.box_error(4), 0)
            self.assertEqual(forward[::-1], [p.step(True) for _ in forward])
            self.assertEqual((p.routes, p.letters), before)
            self.assertEqual(p.tick, 0)

    def test_an_exchange_joins_or_splits_one_cycle(self):
        for p in (Post(3), Post(4, sigma=-1), Post(5, weave=True), Post(4, frozen=True)):
            initial = sum(p.cycles().values())
            total = 0
            for _ in range(32):
                # Count eligible pairs independently, ignoring private waits.
                pairs = sum(sum(map(bool, p.letters[i:i+PORTS])) == 2
                            for i in range(0, p.volume*PORTS, PORTS))
                total += 0 if p.frozen else pairs
                p.step()
                delta = sum(p.cycles().values()) - initial
                self.assertLessEqual(abs(delta), total)
                self.assertEqual(delta % 2, total % 2)

    def test_observers(self):
        self.assertEqual(list(home_gaps([0, 1, 0, 1, 1, 0])), [2, 1])
        with self.assertRaises(ValueError):
            list(home_gaps([1, 2]))
        a, b = (list(three_points(s)) for s in (1, -1))
        self.assertEqual([t for t, home, _, _ in a if home], [0, 4, 8])
        self.assertEqual([r[1] for r in a], [r[1] for r in b])
        self.assertEqual((a[4][2:], b[4][2:]), ((1, 892), (0, 888)))
        self.assertEqual(a[8], b[8])
        self.assertEqual(a[8][2:], (1, 892))
        self.assertEqual((a[9][-1], b[9][-1]), (991, 1772))
        p = Post(4, 19)
        self.assertEqual(p.letters[p.switch[0]], 224)
        self.assertEqual([p.xyz[row[-1]] for row in a[1:4]],
                         [p.xyz[row[-1]] for row in b[3:0:-1]])


class LapTests(TestCase):
    def test_all_maps_miss_a_winding(self):
        maps, returns, track, actual = audit()
        self.assertEqual(maps, {ZERO: 21512})
        self.assertEqual(returns, [0, 4, 14, 18, 22, 32, 64])
        self.assertEqual(track[32], 1414)
        self.assertEqual(actual, (0, 0, -1))
        for cut in range(4):
            self.assertEqual(list(penny(Post(4, 4), track, cut)),
                             [(t, int(t == 64)) for t in returns[1:]])
        with self.assertRaises(ValueError):
            winding(Post(seed=4), track[32:64])

    def test_frozen_windings_can_be_nonzero_and_cancel(self):
        p = Post(8)
        for _ in range(60):
            p.step()
        winds = [winding(p, loop+[loop[0]]) for loop in p.circuits()]
        self.assertEqual(sorted(w for w in winds if w != ZERO), [(-1,-1,0), (1,1,0)])

    def test_four_letters(self):
        tape = period()
        self.assertEqual(len(set(tape)), 22)
        self.assertEqual(tape[10][0], MAP)
        self.assertEqual(sorted(tape[10][1]), [(i, 0) for i in range(4)])
        self.assertEqual(streaks(tape), [2]*4)
        for tag in range(4):
            self.assertEqual(len({letters[tag][0] for _, letters in tape}), 3)
        state = tape[10]
        for _ in range(sum(LENGTHS)):
            state = gate_step(*state, frozen=True)
        self.assertEqual(state, tape[10])

    def test_four_letters_use_the_same_post(self):
        # Embed wait r as a private slot counting down to incoming port a.
        def slot(a, r):
            return a if not r else PORTS+sum(LENGTHS[:a])-a+r-1

        tape = period()
        def embed(state):
            exits, mail = state
            routes = list(range(PORTS+sum(LENGTHS)-4))
            for a, length in enumerate(LENGTHS):
                dest = exits[a]
                routes[a] = slot(dest, LENGTHS[dest]-1)
                for r in range(1, length):
                    routes[slot(a, r)] = slot(a, r-1)
            tags = [0]*len(routes)
            for label, position in enumerate(mail, 1):
                tags[slot(*position)] = label
            return routes, tags

        for t in range(len(tape)):
            routes, tags = embed(tape[t])
            moved, _ = advance(routes, tags, 1)
            self.assertEqual((routes, moved), embed(tape[(t+1) % len(tape)]))

    def test_equal_post_every_edge_every_eight(self):
        for p in (Post(equal=True), Post(chain=True), Post(6, 27, chain=True)):
            initial = deepcopy(p)
            initial.frozen = True
            seen = []
            for t in range(16):
                if t == 4:
                    frozen = p.routes[:]
                    self.assertNotEqual(frozen, initial.routes)
                mapping = initial.routes if t % 8 < 4 else frozen
                self.assertEqual(p.counts(), initial.counts())
                self.assertEqual(list(map(bool, p.letters)), list(map(bool, initial.letters)))
                for i, x in enumerate(p.letters):
                    if x:
                        seen.append(i)
                        self.assertEqual(p.routes[i], mapping[i])
                if t % 4 == 3:
                    self.assertEqual(sorted(seen), list(range(len(p.routes))))
                    seen = []
                p.step()
                initial.step()

    def test_chain_two_readings(self):
        for n in (4, 8):
            launch = Post(n, chain=True)
            p = deepcopy(launch)
            for _ in range(4):
                p.step()
            length, misses, _, left = follow(p)
            self.assertEqual((length, sum(misses.values()), left), (4*(n-1), n-1, 0))
            whole = list(journey(launch, 0, 2*length))
            kept = list(omit_squares(whole))
            self.assertEqual(len(kept), length+1)
            self.assertEqual(len(set(kept)), length)
            self.assertEqual(kept[0], kept[-1])
            self.assertEqual(kept[1:], [p.routes[i] for i in kept[:-1]])
            gaps = list(home_gaps(home_lamp(launch, 0, 2*length)))
            self.assertEqual(gaps, [4, 2*length-4])

    def test_live_laps_and_cutoff(self):
        p = Post()
        for _ in range(4):
            p.step()
        self.assertEqual(follow(p), (12, {}, 12, 2))
        self.assertEqual(follow(p, 3), (12, {}, 3, 2))
        p = Post(16, seed=25)
        for _ in range(64):
            p.step()
        before = p.digest()
        length, misses, _, left = follow(p)
        self.assertEqual((length, sum(misses.values()), max(misses), left), (2292, 456, 38, 0))
        self.assertEqual((before, p.digest()), ("388bd5c9",)*2)

    def test_four_junctions_can_hide_a_change_of_route(self):
        post = Post(16, seed=25)
        initial = post.routes[:]
        slots = {tag: i for i, tag in enumerate(post.letters) if tag}
        visited = {tag: set() for tag in slots}
        changed = {}
        for t in range(65):
            for tag, i in slots.items():
                if i < PORTS*post.volume:
                    visited[tag].add(i//PORTS)
                if t < 64:
                    if initial[i] != post.routes[i]:
                        changed.setdefault(tag, t+1)
                    slots[tag] = post.routes[i]
            if t < 64:
                post.step()
        four = {tag for tag, sites in visited.items() if len(sites) == 4}
        self.assertEqual(len(four), 14600)
        self.assertEqual(len(four.intersection(changed)), 437)
        self.assertIn(17, four)
        self.assertEqual(changed[17], 40)
        self.assertNotIn(9980, changed)
        self.assertEqual(len(visited[22526]), 38)
