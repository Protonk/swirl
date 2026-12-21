# TABANRNG · What the clock kept

*There and Back Again non-random number generator · 17 December 2026*

[Open the plots locally](../../figures/tabanrng.html) · [The conversation about the penny](conversation.md) · [Generator](../../swirl/tabanrng.py) · [Checks](../../tests/test_tabanrng.py)

Eve starts at one and multiplies by three halves. Whenever she reaches two or more, she halves the result. A listener who knows the rule but has the multiplier covered keeps two records.

* At each **tick**, write one for a halving, zero otherwise.
* At each **decision**, write the same bit. A tick earns this second entry only if it narrows the range of possible strides.

Through tick five the records read `01010` and `100`. On the fourth tick Eve crosses the seam and the listener learns nothing new about the stride.

![Three plots of Eve's questions. A bright outer band expands into a spiral of dates. Its waits occupy a single spoke.](dates.png)

We took the polar shutter from [BIDDER](https://github.com/Protonk/BIDDER/blob/46c652004073b6d53fc74ad1e406bb68db220571/experiments/math/benford/shutter_polar.py). Give each decision another step outwards and put the fractional part of the base-ten logarithm of its date around the rim. In the bright outer band Eve gives **8,228 successive ones**. The dates form an arithmetic progression. In the middle picture we stretch the band to fill the disk. On the right we turn the hand by the logarithm of the **wait** to the next question. The wait is constant.

The choice of angle made the spiral. If the first date is $s$ and the wait is $g$, the next dates are $s+jg$. Every tenfold increase makes one revolution. Across the band the last date is about 8,045 times the first. The [live plots](../../figures/tabanrng.html#grooves) also give the same room to the same answers shuffled, and to Python's seeded bits.

## Three knocks without a date

Let Dido arrive late. She knows the rules, including the rooted start. She hears **three consecutive questions**, gets none of the answers, and measures the ratio of the two waits exactly. She has no date of origin.

**If the waits differ, she can recover every decision from launch through the middle knock, up to exchanging zero and one.** She also recovers the three dates in the original tick units. [Try two waits](../../figures/tabanrng.html#ear).

Take five and twelve. Dido gets the dates 12, 17 and 29. The first six answers were `011001` or `100110`. Both histories give those waits. She has no information yet about the answer at 29.

The explanation lies in the [two curves](#what-a-knock-says). Write $q_i$ for the date of decision $i$, $g_i=q_{i+1}-q_i$ for the ensuing wait, and $u_i=g_i/q_i$. The first fraction is $1/2$. A repeat takes $u$ to $u/(1+u)$, below half. A change takes it to $1/(1+u)$, above half.

When the wait changes, $g_{i+1}=q_i$. So the two waits have handed Dido the fraction $u_i$ itself. For $u_i=p/q$, take the smaller of $p,q-p$ over the larger to go back one step. Each step records repeat or change. The denominator strictly decreases until the two parts are equal. Only the start gives half. Both forward maps preserve coprimality, so the reduced denominator really is the date. Append the change that supplied the longer wait.

The fraction for five and twelve runs backwards through $5/12,5/7,2/5,2/3,1/2$. These are exactly the maps $M$ and $F_1$ in [Landfall §5.4](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#54-descend-in-one-coordinate-and-evaluate-in-another). In the terminating binary expansion of Minkowski's question-mark coordinate $Q(u_i)$, the digits before the terminal one say which earlier answers differ from the present one, **most recent first**. A repeat prepends zero. A change prepends one and complements everything before the terminal one, since the two operations on $Q$ are halving and subtracting half from one. For $5/12$ the reading is $.01101_2$.

At the end of the bright spiral, [the test](../../tests/test_tabanrng.py) takes knocks 65,088 through 65,090. The two waits have 2,235 and 2,239 decimal digits. They recover 65,089 decisions up to complementation. Three knocks can be a very expensive observation.

**Two ways to lose the past.** Equal waits give no length. For example, 17, 29, 41 and 29, 41, 53 both report twelve twice. More generally a repeat can be continued indefinitely in a finite prescription by extending the run as far as desired. Now let Dido miss a knock. Eve asks at 12, 17, 29, 41. Omit 29. The waits five and twenty-four give a legal history of nine decisions through the middle knock, at dates 24, 29, 53. Without a launch date Dido can accept a past that never happened.

## A difference you can buy twice

Give a second walk every decision Eve made through tick 65,536. There are 42. Append bits from `Random(25).getrandbits(1)`, drawing once per decision from the same generator. Choose a **single fixed stride** giving that entire record. Both walks start at zero turns. Neither changes speed.

The new bits happen to agree twice more. The first opposite decision comes at question 45. Different instruments give us four dates for finding out which walk we are watching.

| Permitted observation | First difference |
|---|---:|
| Completed turns and the hand on an aligned sixteen-sector dial | 16,867 |
| Same dial rotated half a sector, original turn counter retained | 103,702 |
| Halving reports alone | 190,537 |
| Occasions on which a halving report would narrow the stride | 269,872 |

The first instrument catches the hands on either side of nine sixteenths, after 9,866 completed turns each. The rotated instrument calls both places sector nine. At tick 103,702 the hands straddle twenty-five thirty-seconds instead. Number sectors from zero.

For these walks the jump from **204 sectors to 205** moves the first difference from tick **9,493 to 189,376**. In the [survey of dials](../../figures/tabanrng.html#ruler), adding one sector delays recognition in 135 of 255 comparisons. Doubling can never delay it. Every old boundary stays put.

There is a reason that 16,867 looks familiar to the listener at the door. **Sixteen times 16,867 is 269,872.** For a stride $x$ in turns, count completed turns and name the sector on an aligned $k$-sector dial. Together the two readings give $\lfloor knx\rfloor$ at tick $n$. The dial gives exactly the accumulated count at a later tick in the same walk. In this experiment the first separating multiple of sixteen is the very tick at which one walk asks a new question and the other stays silent.

**A failed check.** We first gave the rotated dial the whole number $\lfloor knx+1/2\rfloor$. That smuggled in a second turn counter. It even allowed a one-sector dial to distinguish the walks at tick 134,936. The listener gets $\lfloor nx\rfloor$ and only the rotated sector label, reduced modulo $k$. At one sector there is only one label. Both dials now wait until 190,537. For $k\ge2$, the aligned and half-sector grids together label the $2k$ half-sectors uniquely. The first difference on the doubled grid is the earlier of their two dates. The one-sector failure stays in the tests.

## What a knock says

[Landfall §6](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#6-read-the-stride-from-the-halvings) gives the schedule. The remaining strides form a half-open interval $[a/b,c/d)$ with $bc-ad=1$, initially $[0/1,1/1)$. The least denominator of a possible interior cut is $q=b+d$. At that tick a zero replaces the upper endpoint with the mediant $(a+c)/q$. A one replaces the lower. A tie goes right.

The next wait is the denominator of the endpoint that stayed. Consequently, if the previous gap was $g$ and the current question is at $q$, the new gap is

* $g$ if the answer repeats,
* $q-g$ if it changes.

The other choice is strictly later since $q-g$ is the preceding question's date, larger than the gap it bought. The first two questions always come at 2 and 3. Starting at 3, [Dido](../../swirl/dido.py) can calculate the earlier possible date $q+g$ and listen once. A knock means repeat. Silence means change. She can now calculate the actual next date either way. She needs a common origin, a reliable tick count and lossless knocks. Running out of tape gives her no answer.

At 190,537 the previous gap was 79,335. Eve changes her answer and schedules 301,739. The second walk repeats and schedules 269,872. **Dido learns Eve's answer almost 32,000 ticks before Eve next knocks.**

Complement every decision and the two endpoint denominators trade places. Every date stays fixed. For irrational strides this reflection exchanges $x$ with $1-x$, including the multipliers three halves and four thirds. With the first answer, Dido can read the whole tape from its dates. With dates alone, both orientations survive. This is the opening [card game](../../welcome/README.md) with a clock doing the work of the lamp.

The *Relative waits* plot divides the next gap by the present date. If this fraction is $u$, the next fraction is $u/(1+u)$ or $1/(1+u)$. Every source draws on the same two curves. Permuting the observed fractions breaks the order that drew them.

## Counts, with the cost of waiting

Read disjoint groups of sixteen bits, most significant first. Use the first byte as column and the second as row. In the table each port supplies 65,536 bits, hence 4,096 pairs. The third column counts how many decisions actually arrived by tick 65,536.

| Walk | Cells on ticks | Decisions by cutoff | Cells on decisions | Longest decision run | Digits in date of decision 65,536 |
|---|---:|---:|---:|---:|---:|
| Eve | 17 | 42 | 820 | 8,228 | 2,288 |
| Eve's decisions shuffled | 17 | 27 | 3,359 | 31 | 10,200 |
| Seed 25 as decisions | 17 | 25 | 3,980 | 18 | 11,267 |
| Same opening | 17 | 42 | 3,982 | 23 | 11,264 |

On the same tick budget Eve supplies just **two** complete decision pairs. Moving the byte grouping by zero through fifteen bits gives 793–822 occupied cells on her full decision tape. The shuffled tape gives 3,354–3,393. Both contain 45,483 ones. Each control starts Python's `Random(25)` afresh. The direct generator and the walk made from its answers share their bits deliberately. The figures describe this run, with no inference of independence or limiting frequencies.

**Why seventeen?** Start a block at phase $z$. The word is determined by the sixteen floors $\lfloor z+jx\rfloor$, $1\le j\le16$. Each can change at most once as $z$ runs round the dial. For an irrational stride the sixteen cuts are distinct and interior. Each increases a cumulative count, giving seventeen words. Stepping by sixteen times an irrational stride visits every open subinterval eventually. The table records that all seventeen already appeared. A finite prefix need not have visited them all.

**Why two lines?** In *Log phase* we give the investigator the hand itself, read to 65,536 equal arcs. Consecutive phases are a fixed translation modulo one, so their plot has two segments up to binning. In the first 4,096 readings the 32 coarser bins receive 123–130 visits each. Permuting the readings preserves every count and scatters the two segments. The direct comparison uses sixteen successive seeded bits per position. The control follows [BIDDER's advice on removing the background](https://github.com/Protonk/BIDDER/blob/46c652004073b6d53fc74ad1e406bb68db220571/experiments/VISUAL-REDUCTION-DISCIPLINE.md).

## Who counted the pennies?

In the stride tree a child born at $b+d$ lasts $b$ or $d$ ticks before the next cut. Its width is respectively $1/[b(b+d)]$ or $1/[d(b+d)]$. Each child therefore earns exactly $1/(b+d)$ when we count stride width times ticks spent in view.

At the split of $[1/2,2/3)$, count grid points on the 840ths, including the left endpoint of each interval. On the left, 84 points last two ticks. On the right, 56 last three. Both earn 168. At the next splits, the two left children earn 120 apiece and the two right children earn 105 apiece. The first division now scores 240 to 210. **The second census has changed the weight of the first decision.** We have a local equality and no consistent fair-coin law from that counting rule.

Any finite answer word can be written into one stride. Follow the cuts and take the mediant of the surviving endpoints. The program reads the entire word back by subtractive division. Prescribing an arbitrarily long word can cost arbitrarily much precision. Supplying the word in advance tells us nothing about how an inhabitant got it.

## Reproduce

From the Swirl root, using the Python standard library.

~~~sh
python3 -m swirl.tabanrng
python3 -m swirl.tabanrng --port answer --count 64
python3 -m swirl.tabanrng --port date --count 12
python3 -m swirl.tabanrng --port phase --bins 16 --count 32
python3 -m swirl.tabanrng --port tick --count 65536 | python3 sampling.py --input - --keep 1/2
python3 -m unittest -v tests.test_tabanrng
python3 figures/draw_tabanrng.py
~~~

The summary prints log base ten of the last date. The table above counts decimal digits. The last command rebuilds the data in the [offline display](../../figures/tabanrng.html) beside its rendering code. The still above is the **Eve alone** view. Decimal angles and screen coordinates use plotting precision.

The generator encloses $\log_2(3/2)$ by dividing the odd power sums for $\operatorname{atanh}(1/5)$ and $\operatorname{atanh}(1/3)$. At scale $2^p$ each term rounded down costs less than one unit. After the first omitted power drops below a unit the remaining geometric tail costs less than two. A comparison straddling the cut doubles $p$ and tries again. The stride is irrational by unique factorisation. The plotting script independently checks all 65,536 decisions from both sides of a 4,700-place decimal calculation.

For finite tick readings the generator can stop once the next possible cut is later than the largest requested denominator. For $N$ dates and $k$ aligned sectors this bound is $kN$, doubled when the half-sector offset is requested. Every remaining stride agrees on the floors in question. This is how we skip the long waits. The inhabitants still pay them.
