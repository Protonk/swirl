"""Compare the undated reports with painting all the arrows in every frame."""

from copy import deepcopy
from itertools import permutations
from unittest import TestCase

from growth.lens.faces import VACANT, isolated, opening, reach
from growth.lens.history import collect
from growth.post import PORTS, Post
from swirl.dido import common_hand


def paint(roads, start, size):
    """Give start face zero. Propagate around the union of actual maps."""
    faces = {start: 0}
    pending = [start]
    while pending:
        x = pending.pop()
        after = (faces[x]+1) % size
        for road in roads:
            y = road[x]
            if y in faces:
                if faces[y] != after:
                    return None
            else:
                faces[y] = after
                pending.append(y)
    return faces


def compare(case, post, steps, seal):
    reports = collect(deepcopy(post), steps)
    size, faces = common_hand(reports.invitations, reports.pairs, seal)
    ordered = sorted(reports.pairs)
    case.assertEqual((size, faces), common_hand(reports.invitations, ordered, seal))
    case.assertEqual((size, faces), common_hand(reports.invitations, reversed(ordered), seal))
    start = post.letters.index(seal)
    initial = post.letters.copy()
    limit = next(len(c) for c in post.circuits() if start in c)
    roads = [post.routes.copy()]
    for _ in range(steps):
        post.step()
        roads.append(post.routes.copy())
    # The opening circle already excludes any size not dividing its length.
    for d in range(1, limit+1):
        if limit % d:
            continue
        phase = paint(roads, start, d)
        case.assertEqual(phase is not None, size % d == 0)
        if size == d:
            case.assertEqual(len(phase), sum(reports.invitations[k][1] for k in faces))
            case.assertEqual(faces, {tag: phase[x] for x, tag in enumerate(initial)
                                     if tag and x in phase})
    return size, reports


class ClockHistoryTests(TestCase):
    def test_two_sixes_do_not_make_one_six(self):
        post = reach(opening(5), 80)
        self.assertEqual(isolated(post, 966), ((102,), (48,54)))
        self.assertEqual((post.letters[965], post.letters[966]), (91,271))
        places = next(c for c in post.circuits() if 966 in c)
        self.assertEqual(post.letters.index(271)//PORTS, 40)
        marked = post.letters.index(143)
        self.assertEqual(marked, 1522)
        self.assertEqual(compare(self, deepcopy(post), 1, 271)[0], 6)
        size, reports = compare(self, deepcopy(post), 5, 271)
        self.assertEqual((size, reports.ready, reports.invitations[91]), (2,86,(143,4)))
        self.assertTrue({(91,271), (143,271)} <= reports.pairs)
        for t in range(81, 85):
            old = post.routes.copy()
            reach(post, t)
            if t > 81:
                self.assertTrue(all(post.routes[i] == old[i] for i in places))
            self.assertEqual(sorted(len(c) for c in post.circuits()
                                    if {965,966}.intersection(c)), [48,54])
        self.assertEqual(post.letters[marked], 91)
        self.assertEqual((post.letters[963], post.letters[983]), (271,143))
        self.assertEqual(post.letters.index(271)//PORTS, 40)
        self.assertEqual(isolated(post, 963), ((48,54), (102,)))
        self.assertEqual(compare(self, post, 1, 271)[0], 6)

    def test_the_history_that_arrives_at_58(self):
        start = reach(opening(), 51)
        self.assertEqual(next(len(c) for c in start.circuits()
                              if start.letters.index(122) in c), 10)
        self.assertIn(start.letters.index(218), next(c for c in start.circuits() if 613 in c))
        for end, hand, population in ((53,6,10), (58,6,11), (59,2,76)):
            size, book = compare(self, deepcopy(start), end-51, 17)
            self.assertEqual(size, hand)
            self.assertEqual(len(common_hand(book.invitations, book.pairs, 17)[1]), population)
        reach(start, 58)
        self.assertEqual([start.letters[i] for i in (504,511,995,1006)], [218,122,17,153])
        self.assertEqual(isolated(start, 504), ((48,204), (252,)))
        self.assertEqual(compare(self, start, 1, 218)[0], 12)

    def test_all_components_on_four_active_or_vacant_stops(self):
        p = Post(3)
        for perm in permutations(range(4)):
            for mask in range(1, 16):
                # Pad with fixed, empty places. Only the first four are in play.
                p.routes = list(perm)+list(range(4, len(p.routes)))
                p.letters = [i+1 if mask >> i & 1 else 0 for i in range(len(p.routes))]
                for root in filter(bool, p.letters):
                    compare(self, deepcopy(p), 5, root)

    def test_longer_windows_and_changed_launches(self):
        for p in (opening(), opening(sign=-1), opening(swap=VACANT)):
            reach(p, 51)
            for n in (0,2,4,20,100):
                compare(self, deepcopy(p), n, p.letters[613])
