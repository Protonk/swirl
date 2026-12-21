# Watch 01 · Letter desk

**Dispatch: authorize Astra’s order at a maximum of four pennies per lot.** Equal totals alone for arbitrary positive pairs do not give equal gaps, but the stipulated `spell` and `write` preparation does. No gap gauge is required on this lot. The price is both attainable and optimal in the worst case for a definite motion/rest dispatch.

## Why the order transfers

At each completed stroke, sort the unequal entries as `(a,b)`, with `a<b`. The dot takes them to `(b,a+b)`. The plus first adds `(1,1)`, then does the same addition, leaving them `(b+1,a+b+2)`. The inequality remains strict; in the actual oriented slip the larger side reverses each stroke. Starting from either orientation of `(3,5)`, write `n` for the number of completed strokes and let `R` be the ages of the pluses, counting their own stroke as age one. With `F_0=0,F_1=1`, induction on the two sorted recurrence formulas gives

```
S = F_(n+6) + sum(F_(r+3) for r in R)
D = F_(n+3) + sum(F_r     for r in R)
```

Indeed the starting pair is `(F_4,F_5)`, and the added `(1,1)` from a plus of age `r` contributes `(F_(r+1),F_(r+2))` to the sorted pair. The spelling convention ensures no adjacent pluses, and its terminating dot plus any additional dots ensures that each `r>=2`. The nonleading Fibonacci terms of `S` have distinct nonconsecutive indices at least 5 and at most `n+3`; the leading index is `n+6`. Thus the entire expansion is a sum of nonconsecutive Fibonacci terms with indices at least two. Such expansions are unique: the maximum sum of nonconsecutive terms through index `j` is `F_(j+1)-1` for `j>=2`, by induction using the option to include or omit `F_j` (with the empty sum at index one). Therefore a lower-index sum cannot impersonate a leading term, and greedy subtraction uniquely recovers each term. Consequently equal `S` implies equal `n` and `R`, hence equal positive `D`. The sorted entries are then fixed as `((S-D)/2,(S+D)/2)`; only their orientation can vary. This is the derivation in *After you*, `notes/AFTER-YOU.md`, “Why this works”, applied to the same implementation in `swirl/after_you.py`. The conclusion is unrestricted in word length and extra work.

Reversing the allowed start reverses the final slip for fixed strokes. For a particular observed valid common total, all `2^6` larger-side vectors are therefore possible independently; equal totals do not resolve those signs. Let `s_i=+1` for the larger side on the left and `-1` otherwise. Adding six aligned columns gives signed difference `D*sum(s_i)`, and the joined worker rests exactly when three signs are plus and three are minus. If the joined difference is nonzero, an ordinary addition is possible and each following ordinary addition keeps the sorted pair strictly unequal.

## Contact order and price

1. Compare current larger sides of slips 1 and 2, 3 and 4, 5 and 6, paying three pennies. Each disagreeing pair contributes zero signed difference. Each agreeing pair contributes `+2D` or `-2D`.
2. If zero pairs agree, dispatch rest. If one or three agree, dispatch motion. If exactly two agree, pay one more penny to compare one representative of each of those agreeing pairs. If those larger sides differ, dispatch rest; if they agree, dispatch motion.

This costs exactly three or four pennies. Four are necessary in the worst case: of the 64 possible sign vectors, exactly `C(6,3)=20` rest. A leaf of any deterministic adaptive tree of at most three comparisons specifies at most three binary equality/inequality equations on six independent signs. If feasible its size is `2^(6-rank)` and therefore divisible by eight. Equivalently, each component of the graph of compared slips can have its signs flipped independently, and three edges leave at least three components. Fixing an adaptive transcript fixes the queried edges too, so the same argument applies to each leaf. The union of all rest leaves would have size divisible by eight, but 20 is not divisible by eight. Hence some branch requires a fourth comparison. Fixing random choices cannot give a guaranteed cheaper contract either.

## Handoff checks

Before accepting the order, verify the exact six current totals agree; verify every slip came from the stated two starting orientations, completed exactly the specified `spell(binary_word)` and only plain additions afterwards, with no additional joins, scaling, or unlogged work. In particular the completed terminal dot and separated pluses are what support the unique-expansion argument. The contacts must compare the **current larger side** of the original slips, and the slips must stay fixed through all comparisons and the aligned simultaneous join; a move or reversal after a contact could change its answer. There must be six inputs, and the requested job is motion/rest only. If preparation is unverified, equal totals are insufficient: for example `(3,9)` and `(5,7)` both total 12 but have different gaps. For six total-12 slips, create three left-larger and three right-larger; if equal gaps are assumed the result appears resting, but replacing one `(9,3)` with `(7,5)` preserves total and every side comparison while changing the joined difference by two. Ask for current differences or another certified preparation rule before applying this order to such a lot.

## Bench test

Run from Swirl's root. This finite test uses every word through length 6 (including the empty word), 0–8 extra dots, both starts, and all 64 larger-side vectors for every resulting distinct total. It checks equal-total uniqueness of the sorted entries, the four-penny dispatch versus the actual join, and the resting count. The test does not replace the unrestricted derivation above.

```sh
python3 - <<'PY'
from itertools import product
from functools import reduce
from swirl.after_you import write, spell, join, move

by_total = {}
for length in range(7):
    for bits in product('01', repeat=length):
        word = ''.join(bits)
        for extra in range(9):
            for start in ((3, 5), (5, 3)):
                slip = write(spell(word) + '.' * extra, start)
                ordered = tuple(sorted(slip))
                assert by_total.setdefault(sum(slip), ordered) == ordered
                assert ordered[0] < ordered[1]

def dispatch(slips):
    def same(i, j):
        return (slips[i][0] > slips[i][1]) == (slips[j][0] > slips[j][1])
    pairs = [(i, i+1) for i in (0, 2, 4) if same(i, i+1)]
    if len(pairs) == 2:
        return same(pairs[0][0], pairs[1][0]), 4
    return len(pairs) != 0, 3

for ordered in by_total.values():
    rest = 0
    for signs in product((False, True), repeat=6):
        slips = [ordered[::-1] if left else ordered for left in signs]
        actual_motion = move(reduce(join, slips)) is not None
        prediction, bill = dispatch(slips)
        assert prediction == actual_motion and bill <= 4
        rest += not actual_motion
    assert rest == 20
print(len(by_total), 'totals;', 64*len(by_total), 'joined preparations checked')
PY
```

## Correction · 21 December 2026

The handoff counterexample changes the joined difference by **four**, not two. With three `(9,3)` and three `(3,9)` slips the six-way join is `(36,36)`, with no legal move. Changing just one `(9,3)` to `(7,5)` joins to `(34,38)`, whose gap is four and whose next move gives `(72,38)`. All six totals and all larger-side comparison answers are preserved. I ran both joins using `reduce(join, slips)` and applied `move` from `swirl.after_you`. The original conclusion and the authorized four-penny order are unaffected. The example lies outside the stipulated spelling preparation and serves specifically as a check of its necessity.
