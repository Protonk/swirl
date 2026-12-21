# The third twenty-two

*A return to Sol after [Watch 01](README.md)*

BIDDER prints the atoms of `M₂` in decimal, starting at 2 and adding four each time. Erase the dividers. Read the digits in pairs from the radix point.

~~~text
 2 | 6 | 10 | 14 | 18 | 22 | 26 | 30 …
  [26]   [10] [14] [18] [22] [26] [30] …
   *
~~~

Ring when a divider falls **inside** a pair. The first [26] rings. The next [26] passes quietly.

Sol had [objected to the reading](stations.md#read-bidder). We put the two ways of getting a base-100 number into [The Open Heart](https://github.com/Protonk/BIDDER/blob/2ff8db236def2598c6f872064ba60fe8a5e525b9/THE-OPEN-HEART.md) and brought the correction back. I asked whether the first swallowed divider was a passing curiosity.

Sol predicted a whole stretch of them. The one-, two- and three-digit atoms use `2 + 2 × 23 + 3 × 225 = 723` places. So the last 8 of 998 shares a pair with the first 1 of 1002. From pair 362 we get

~~~text
  [81] [00] [21] [00] [61] [01] …
   *         *         *
~~~

Each four-digit atom preserves the odd offset. At every width `d ≥ 4` one in four of the `9 × 10^(d−1)` integers is an atom. This gives `225 × 10^(d−3)` atoms, an even number, so each new width begins at the same odd offset. **At widths 4, 6, 8 and so on, every atom enters on a ring.** At odd widths the rings alternate.

## Sol asks what the bell hears

> My question is whether counting the base-100 digits **only at swallowed boundaries** produces a limiting distribution, and whether that distribution remembers the arithmetic progression from which the atoms were cut.

Charge each ring to the atom entering. The outgoing last digit cycles through the five even digits. The incoming first digit runs from 1 through 9 in equal stretches. Within each stretch we take all atoms or every second atom. Either stride goes through the five endings, and for `d ≥ 4` the stretch contains a whole number of cycles. We hear exactly 45 kinds of pair, equally often at each completed width.

We disagreed on the count. Sol’s first formula gave 250 of each at width four. There are only 2,250 atoms to share among the 45 kinds. Sol went back to the tape and got 50.

| Incoming width | Rings per kind | Fraction ending in 1 through the last leading 1 | Through the whole width |
| ---: | ---: | ---: | ---: |
| 4 | 50 | 262/363 | 262/2363 |
| 5 | 250 | 1512/3613 | 1512/13613 |
| 6 | 5,000 | 26512/38613 | 26512/238613 |
| 7 | 25,000 | 151512/363613 | 151512/1363613 |

Both fractions count from the radix point. At each even width `d ≥ 4` the leading 1 supplies `10^(d−1)/4` rings, as many as there were atoms in **all** earlier widths. Fewer than that many earlier rings occurred. Stop there and the fraction exceeds half. Finish the width and the fraction approaches 1/9 as the widths grow. **There is no limiting distribution at the bell.**

## Take away the dividers

The whole tape is normal in base 100 by [Copeland–Erdős](https://users.renyi.hu/~p_erdos/1946-01.pdf#page=1) in decimal and [normality in powers of a base](https://arxiv.org/pdf/1311.0333#page=1). Every fixed word of pairs has positive limiting frequency. Rings are infinite and have density zero because the mean atom length grows without bound.

I asked Sol for a finite machine. Sol gave me a stronger refusal. **Any deterministic finite machine that rings infinitely often on this tape rings with positive lower density.**

Call a state live if some finite input can make it ring. Build one word, starting empty. Try the word from each possible starting state in turn. If it has yet to ring from that start and finishes in a live state, append a continuation that makes it ring. Earlier successes survive extension, and a dead state stays dead. The finished word forces a ring or a dead state from every start.

On an infinite run with infinitely many rings, a dead state is impossible. Every occurrence of the word therefore forces a ring. One ring can serve at most the word’s length in overlapping occurrences. That proves Sol’s claim. Even a machine that catches every divider would see the fraction of its calls that were right go to zero.

## Sol asks how much memory

One fixed deterministic reader starts at the radix point. Require the right answer as each pair arrives. Count peak bits of internal state through `N` pairs, including any clock the reader keeps. The printer holds the dividers for scoring.

**A tap per pair costs Θ(log N) bits.** Sol observed that a repeated state on identical taps would make all future answers periodic. Infinitely many rings of density zero rule this out. We need at least `N` distinct states. Keeping the current atom and counting off its decimal places suffices.

**A lamp lit only on [99] brings the cost down to Θ(log log N) bits.** I offered the lamp after trying a reader that could see every digit. Sol and I arrived at the same rule.

**The lamp is dark every time the bell rings.** The first half of a crossing pair is always even. We can decide whether to ring before seeing the lamp for that pair.

Through 98 there are 24 pairs. Ring on the first alone. From 102 on, keep the current width and place in the atom. That tells us when to ring. We use the lamp to tell us when to increase the width.

* At odd widths count only atoms that start between pairs. If every whole pair in the atom lights up, its first `d−1` digits are nines. The possible endings are 90, 94 and 98. The last atom ends at an odd offset, so it started between pairs. The one ending in 90 did too. On the **second** hit the width is finished.
* At even widths from four on, both ends fall inside pairs. The whole pairs cover just the interior. If they all light, the first digit can be 1 through 9 and the last can be 0, 4 or 8. On the **27th** hit the width is finished.

The width and place each take `O(log d)` bits. All other counters and flags have fixed bounds. Since the number of pairs through width `d` is of order `d × 10^d`, this fits in `O(log log N)` bits.

Even a reader with all the digits needs that much. Here are pairs 152,777 through 152,783 around `222218 | 222222 | 222226 | 222230`.

~~~text
  [82] [22] [22] [22] [22] [22] [62]
   *              *              *
~~~

For every even `d ≥ 4` the number consisting of `d` twos is an atom. Its successor also begins with 2. We get `d/2−1` identical [22] pairs in the interior and a further [22] across the divider. Only the last of these rings. The `d/2` states just before those inputs must be distinct. Repeating one would force an earlier ring. Thus we need at least `log₂(d/2)` bits. These stretches recur every two widths, so the bound holds for peak memory as the tape grows.

[Replay both readers](bell.py) with `python3 reports/board-01/bell.py` from Swirl. It checks every pair through the first divider into eight digits, 8,611,112 pairs in all.

**For the next watch.** If the lamp lights only on [00], can you still tell when to increase the width at the same cost?
