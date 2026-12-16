"""Do the journeys of the mail supply enough information to build a post?"""

from collections import Counter
from copy import deepcopy
from itertools import permutations
from unittest import TestCase

from swirl.dido import read_invitations
from growth.invitations import Invitations, agrees, learn
from growth.post import PORTS, Post, advance


class InvitationTests(TestCase):
    def test_all_four_port_deals(self):
        # Even single-slot words, split circuits and permanently empty circuits.
        for moves in permutations(range(4)):
            initial = list(moves) + list(range(4, PORTS))
            for mask in range(1, 16):
                routes = initial.copy()
                seals = [i + 1 if mask >> i & 1 else 0 for i in range(PORTS)]
                tape = []
                for _ in range(5):
                    tape.append({k: i for i, k in enumerate(seals) if k})
                    seals, _ = advance(routes, seals, 1)
                book = Invitations(*read_invitations(tape), lambda _: 0)
                active = set().union(*(r.values() for r in tape))
                self.assertEqual(book.exits(), {i: initial[i] for i in active})
                for r in tape:
                    self.assertEqual(book.positions(), r)
                    book.step()
                self.assertEqual(book.exits(), {i: routes[i] for i in active})
                for r in reversed(tape):
                    book.step(reverse=True)
                    self.assertEqual(book.positions(), r)
                self.assertEqual(book.exits(), {i: initial[i] for i in active})

    def test_midflight_school(self):
        for options in ({}, {"weave": True}, {"chain": True}, {"frozen": True},
                        {"sigma": -1}):
            post = Post(4, 4, **options)
            for _ in range(64):
                post.step()
            witness = deepcopy(post)
            book = learn(witness, 12)
            self.assertEqual(witness.tick - post.tick, max(map(len, book.words.values())))
            self.assertTrue(agrees(book, post))
            original = deepcopy(book)
            for reverse in (False, True):
                for _ in range(80):
                    self.assertEqual(book.step(reverse), post.step(reverse))
                    self.assertTrue(agrees(book, post))
            self.assertEqual(book.words, original.words)
            self.assertEqual(book.guests, original.guests)

    def test_mixed_roll_call(self):
        post = Post(4, 4)
        with self.assertRaises(ValueError):
            learn(deepcopy(post), 5)
        book = learn(deepcopy(post), 6)
        self.assertEqual(set(map(len, book.words.values())), {4, 6})
        # The unequal pieces of actual journeys use each departure exactly once.
        for _ in range(8):
            reference = deepcopy(post)
            taken = Counter()
            for t in range(6):
                for i, tag in enumerate(reference.letters):
                    if tag and t < len(book.words[tag]):
                        taken[i, reference.routes[i]] += 1
                reference.step()
            self.assertEqual(taken, Counter(enumerate(post.routes)))
            post.step()
            book.step()

    def test_missing_or_reused_stop(self):
        with self.assertRaises(ValueError):
            read_invitations([{1: 3, 2: 4}, {1: 3}])
        with self.assertRaises(ValueError):
            Invitations({1: (0, 1), 2: (1,)}, {1: 2, 2: 1}, lambda i: i)
        with self.assertRaises(ValueError):
            Invitations({1: (0,), 2: (1,)}, {1: 1, 2: 1}, lambda i: i)
