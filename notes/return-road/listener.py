"""Finite listener-side checks for reversal using ordinary Swirl slips."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.slips import join, move
from swirl.nine import listen as nine_listen


def reverse(slip):
    return (slip[1], slip[0])


def word_stream(slip, limit=8):
    """Spoken sums, stopping when the current slip rests."""
    words = []
    current = slip
    for _ in range(limit):
        nxt = move(current)
        if nxt is None:
            break
        words.append(sum(current))
        current = nxt
    return tuple(words)


# Both primitives commute with global reversal, including their words.
for a, b, c, d in product(range(1, 8), repeat=4):
    x, y = (a, b), (c, d)
    moved = move(x)
    assert (None if moved is None else reverse(moved)) == move(reverse(x))
    assert reverse(join(x, y)) == join(reverse(x), reverse(y))
    assert word_stream(x) == word_stream(reverse(x))
print('reversal symmetry checked on 7^4 positive slip pairs')

# Matched ordered openings. Compare a swapped and a kept return.
checked = 0
for a in range(1, 12):
    for b in range(a + 1, 12):
        control = (a, b)
        sent = sum(control)
        travelled = move(control)
        assert travelled is not None
        swapped = join(control, reverse(travelled))
        kept = join(control, travelled)
        swapped_words = word_stream(swapped, 2)
        kept_words = word_stream(kept, 2)
        assert swapped_words == tuple(nine_listen(swapped, 2))
        assert kept_words == tuple(nine_listen(kept, 2))
        if b == 2 * a:
            assert kept == (4 * a, 4 * a)
            assert kept_words == ()
            assert len(swapped_words) == 2
            continue
        assert len(swapped_words) == len(kept_words) == 2
        swap_trip = (sent, *swapped_words)
        keep_trip = (sent, *kept_words)
        swap_gaps = (swap_trip[1] - swap_trip[0],
                     swap_trip[2] - swap_trip[1])
        keep_gaps = (keep_trip[1] - keep_trip[0],
                     keep_trip[2] - keep_trip[1])
        assert swap_gaps[0] == swap_gaps[1]
        assert keep_gaps[0] != keep_gaps[1]
        checked += 1
assert checked == 50
print('matched-start gap test passed for', checked,
      'pairs; b=2a boundary has no kept listener word')

# Actual (3,5) target and paired counterfeit. Both emit the same sendoff,
# deliver the same ordered slip, and give the same listener words.
control = (3, 5)
target_start = (3, 5)
target_after = move(target_start)
target_delivery = join(control, reverse(target_after))
target_words = word_stream(target_delivery, 2)

fake_control = (3, 5)
fake_start = (5, 3)
fake_after = move(fake_start)
fake_delivery = join(fake_control, fake_after)
fake_words = word_stream(fake_delivery, 2)

assert sum(target_start) == sum(fake_start) == 8
assert target_after == (8, 5) and fake_after == (5, 8)
assert target_delivery == fake_delivery == (8, 13)
assert target_words == fake_words == (21, 34)
assert target_words == tuple(nine_listen(target_delivery, 2))
print('3,5 report:', 'sendoff', sum(target_start), 'delivery', target_delivery,
      'listener words', target_words)
print('counterfeit report:', 'sendoff', sum(fake_start), 'delivery', fake_delivery,
      'listener words', fake_words)
