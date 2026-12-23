"""Run Reed's original audit, then replay the return check from the Swirl root."""
from itertools import permutations, product
from pathlib import Path
from runpy import run_path

audit = run_path(str(Path(__file__).with_name("audit.py")))
live = audit["live"]
routes = audit["routes"]


def local_trials(arrival):
    # All three possible first joins, including the one that leaves the tag unused.
    trials = list(routes((live.P, (12, 6), arrival)))
    assert len(trials) == 3
    assert sum((12, 6) in path[-1] for _, path in trials) == 1
    return [calls for calls, _ in trials]


trials = [local_trials(arrival) for arrival in live.ARRIVALS]
assert sorted(trials[0]) == [(140, 216), (158, 240), (158, 240)]
assert sorted(trials[1]) == [(195, 305), (213, 329), (213, 329)]

checked = 0
tapes = {}
for a, b in product(range(2), repeat=2):
    tapes[a, b] = set()
    for left, right in product(trials[a], trials[b]):
        calls = left + right
        # Permute occurrences. Equal calls still occupy distinct places.
        for order in permutations(range(4)):
            bits = tuple(calls[i] % 2 for i in order)
            assert (bits[:3] == (0, 0, 0)) == (a == b == 0)
            tapes[a, b].add(bits)
            checked += 1
assert checked == 864
assert tapes[0, 1] == tapes[1, 0]
print(checked, "return trials. Only EE starts with 000. EJ and JE agree as sets of tapes.")
