# A star of silences

A letter arrives at your junction for the first time. Start a clock. **Can you tell which way the mail is going without ever seeing it move?**

[Try the appointments](tapes.html#direction) before reading the answer. On a Mac, run `open growth/tapes.html` from the root and choose **Which way?** The [corona](tapes.html) and [two tapes](tapes.html#reader) use the same mail. Everything runs offline.

[Take away the clock.](#no-fourth-visit) Can the letters themselves do the work of those appointments?

What if it takes six knocks to get a reply? [One bell, two observers](EXPOSURES.md) puts a second listener at the same junction. [Try the bell](tapes.html#bell).

## The deal

Use the [open post](ROOM.md), side four, seed four, straight launch. Open at 80 and call that knock $t=0$. Compare local switches with the same exits held fixed at opening. Neither post reads the tapes.

Each physical junction in each town writes one bit before the letters depart. Write 1 if one or more of the 24 inputs carry mail, 0 otherwise. A private wait halfway down an edge occupies neither junction. The [recorder](tapes.js) keeps the times of the ones. This specifies the entire tape, including the zeros before first contact. A junction starts reporting only with its first 1. This convention lets us count reports on an infinite grid.

A **completed silence** is a positive run of zeros between ones. The **open silence** is the positive age of the last 1 at the cut. It might end next knock. A separate permission lets a junction read all the seals that arrive together when a silence ends. The investigator can also compare the complete traffic.

At $(-1,-3,-2)$ both histories begin `010101`. Both letters breaking the first silence bear seal 80. The second silence ends with 82 locally and 9 with the exits held. Through knock 5 every binary tape in the two posts still agrees. At knock 6 one of the first disagreements occurs at $(2,0,-3)$. One observer closes a three-knock silence. The other counts a fourth zero. [Finite check](../tests/test_tapes.py)

## Two appointments

Tell the inhabitant they live in the wake of one of the [two outward travelling groups](ROOM.md#what-stays-together) in the local post. They know this game's calibration. They get no coordinates, calendar, neighbour reports, counts or names. They can hear the first arrival and make appointments relative to it. Call that first knock zero.

Use the fresh strips $-234\le x<-230$ and $650\le x<658$, and all their successive translates outward. Include every junction that ever receives a letter there. Left and right are names for the two calibrated groups. A reflection of the world together with its instructions would still require a convention about those names.

| Appointments | Left, 76 junctions per strip | Right, 60 junctions per strip |
|---|---|---|
| 7, 8, 22 | 74 hear `000`, 2 hear `101` | 30 hear `001`, 30 hear `010` |
| 8, 26 | 76 hear `00` | 30 hear `01`, 30 hear `10` |
| 86, 156 | 38 hear `01`, 38 hear `10` | 60 hear `00` |

Ask at 8 and 26. A single flash means right. No flash means left. Come back at 86 and 156 and **the same rule points the other way**. The first schedule in the table settles it earlier by taking the parity of three answers.

These appointments were found by searching the tapes. Here is the price for fixed appointments.

* No single knock suffices, however long the wait. At zero both groups always flash. At every positive knock at least one junction in each group is quiet.
* No two distinct appointments through 25 suffice. The [test](../tests/test_tapes.py) compares all 300 positive pairs. Knock zero contributes no distinction.
* Even the entire record through 21 can fail. $(-233,3,0)$ and $(657,0,5)$ both flash only at 0 and 18 in that interval. Only the latter flashes at 22.

### Why two strips suffice

The [return check](packets.py) starts at 4,096. No letter has yet visited either strip. The middle stays inside. On the left each block of 80 knocks repeats four cells farther left. On the right each block of 52 repeats eight cells farther right. The check compares the wiring as well as the occupancy.

Take a single junction visit in one block. Exactly one nonnegative translate of it lands in the chosen strip of width equal to the advance. [Put it there](tapes.py), advancing the clock by the corresponding number of whole blocks. Do this for every visit, combining simultaneous letters. This gives every one in each tape for all time. The rest is zero. Each farther strip adds one block to every date. Starting the clock with first contact removes that shift.

| One fresh strip | Junctions | Occupied knocks | Completed silences | Even lengths | Longest silence completed |
|---|---:|---:|---:|---:|---:|
| Left | 76 | 360 | 284 | 42 | 123 |
| Right | 60 | 2,074 | 2,014 | 0 | 57 |

In both strips every occupied knock is isolated. On the right, 124 of the silences end with several letters together.

The promise matters. In the [control census](tape-data/controls.csv), read every junction first reached by 8,036 in those strips and farther out. With the exits held, 4,252 of 4,399 on the right also give `00` at 8 and 26. Open at 90, where the winding axis has changed, and try the two sides $y<-32$ and $y\ge32$. With local switches, 11,574 of 12,090 on the positive side give `00`, as do all 14,636 on the negative side.

## No fourth visit

Keep the same two fresh strips. Disconnect the clock. The switch can act when there is mail. Nobody tells it that a visit was the last. Give it the same instructions everywhere, with no preferred entrance. It may tell whether two visits used the same door.

The switch already has to do something different when exactly two arrive. In the two strips this happens only on the right. A visit with a pair will do. Give it a four-bit register, initially zero, which advances on each visit. A carry will also do. On the left there are at most fifteen visits. The [referee](tapes.py) counts the junctions that can speak.

| Instrument | Of 76 on the left | Of 60 on the right |
|---|---:|---:|
| A trade | 0 | 8 |
| A trade or a carry | 0 | 32 |
| Marks on the doors | 26 | 60 |

For the third trial take away the register. Put a bit at each entrance, initially clear. Read the bit under a lone letter, or write `x` for a pair. Turn over the bits at the occupied entrances. Wire the following short sequences into the [listener](../swirl/dido.py). It speaks on the first match from the opening.

* Left on `000`, `0011`, `001010`.
* Right on `0x`, `0101`, `0100`, `001x`, `001011`, `00101x`.

This costs the bits and a means to keep one's place in the instructions. The [check](../tests/test_tapes.py) compares every prefix with all the records from the other strip. Whole towns translate with their entrances intact, so the same check serves on every farther strip.

Each of the remaining fifty junctions hears `010`. Three lone letters use the same door. At $(653,0,4)$ on the right the first **four** visits use the same door. Even a perfect memory of which doors were used gives the fifty no occasion on which they could safely say left. The investigator can see that they will never have a fourth visit.

The clean opening does work too. At $(-232,-1,0)$ on the left the first six visits use doors 7, 5, 18, 7, 5, 18. Leave a mark on door 5. The listener says right on the fourth visit. Every letter took the same road.

## The same tape forever

Take $(650,0,2)$ and $(658,0,2)$. Their first letters arrive at 4,236 and 4,288. On their own clocks both get 114 flashes, the last at 512. Their binary tapes agree forever.

At 18 each sees letter 1. Three quiet knocks follow. At 22 the first receives **273** and the second receives **24**. The same three exchanges of names apply to the entire translated group. Even a record of which seals equal which earlier seals survives this renaming. Recognizing a particular shared seal is a stronger permission.

Across all 60 pairs of junctions, 30 see a change of names and 212 silences close with different sets of seals. Go another eight cells and every name agrees again.

## A star of silences

![The same 17,588 junctions in the local and held posts, with amber bands of completed silences inside a blue-green arc of open silences.](tape-data/corona.png)

[BIDDER's corona](https://github.com/Protonk/BIDDER/blob/46c652004073b6d53fc74ad1e406bb68db220571/experiments/acm-champernowne/base2/art/rle/corona_attempt.py#L34-L107) puts a binary stream at each angle. Its radius is the length of a run of zeros. We can build that record with a lamp.

Let $H(k)$ count completed silences of length $k$ on one tape and let $a$ be its current age. Each visit lights the lamp through age $A$ inclusive. [Dido](../swirl/dido.py) counts dark knocks since first contact.

$$
D(A)=\sum_{k\ge1} H(k)\max(k-A,0)+\max(a-A,0).
$$

A run contributes one knock at each age from one through its length. Taking two differences therefore gives, for $k\ge1$,

$$
D(k-1)-2D(k)+D(k+1)=H(k)+[a=k].
$$

The last term matters. A run-length encoder stopped today counts an open silence at its present length. A recorder waiting for the next letter to complete that run omits it. Even a perfect measurement of $D$ at **every** memory cannot tell which run was open. The tapes `10100` and `10010` have the same curve and different present ages.

### Choose a silence. Choose a quiet knock.

Pool all the reports from the local post, counting each nonempty open run once at its current length.

| Elapsed | Open runs as a share of all runs | Zeros in open runs as a share of all zeros |
|---:|---:|---:|
| 4,096 | 1.068% | 77.920% |
| 8,192 | 1.028% | 88.290% |
| 16,384 | 1.008% | 93.977% |
| 32,768 | 0.998% | 96.946% |
| 65,536 | 0.994% | 98.462% |

At the last cut 138,010 silences remain open and 13,752,458 have ended. The open ones account for **4,455,538,245** quiet knocks, the completed ones for **69,589,286**. These are counts across junctions, so several quiet knocks can accrue at the same time. The longest completed silence in this replay is 123. The oldest open one is 65,529.

Changing the opening can erase the effect. At elapsed 4,096 the share of quiet knocks in open runs is 1.35% for opening 89, 87.08% for 90 and 0.75% for 91. The first and third openings confine the mail.

### The spiral

![The same two recordings with a linear radius. A thin blue-green spiral winds from the edge almost to the centre of each disk.](tape-data/linear.png)

There is a limit calculation for the local post at opening 80. Count junctions reached by time $T$. Every block on the right adds a translate of 60 first contacts every 52 knocks. On the left it adds 76 every 80. The bounded remainder contributes only finitely many junctions. Consequently

$$
N(T)=cT+O(1),\qquad c=\frac{60}{52}+\frac{76}{80}=\frac{547}{260}.
$$

Every junction in the fresh strips has its last visit within a fixed number of knocks of its first. There are just 136 tapes to check up to translation. For a junction first reached at $s$ the present age is therefore $T-s+O(1)$. Summing over reporting junctions gives $cT^2/2+O(T)$ zeros in open silences. All completed silences together contribute only $O(T)$ zeros. Each passing group has a bounded stay at each junction and the bounded remainder can contribute only a constant number of zeros per knock.

In fact, almost every quiet knock in the limit belongs to a silence that **will never end**. The part before the last visit in each fresh strip costs only bounded time per junction. This conclusion uses the return certificate. A silent inhabitant with only a finite tape has no such certificate.

Order the tapes by first contact, starting at the top and turning clockwise. Before binning, the fractional angle of that junction is $s/T+O(1/T)$ turns. Give its present silence a linear radius in units of $T$. Except for the bounded remainder, the marks approach

$$
r=1-\frac{\theta}{2\pi}
$$

with angle in radians. The traffic supplies the steady rate and bounded stay. We supply the ordering and the clock scale. Shuffle the angles and the spiral comes apart while every count survives.

### How to read the plates

The headers pool all reports. Each disk instead gives each junction equal weight. Choose one vote per silence or per quiet knock. Normalize the selected runs within each junction, giving an empty selection zero. Average those profiles in up to 1,024 sectors. The two posts have the same first contacts, so each angle compares the same addresses. **Position** sorts by $x,y,z$. **Shuffled** uses a fixed hash. Selecting an angle opens one junction in that sector.

Amber shows completed runs, blue-green shows open ones. The two colour scales are logarithmic from $10^{-5}$ to one and add where they overlap. **All lengths** assigns a band to each of the first 32 lengths, then 32 bands with geometrically spaced upper bounds rounded to whole knocks. **Linear clock** gives 128 equal bands. The two close views crop without renormalizing. The disks show a census made by the investigator. No individual observer receives everyone else's tape.

## Checks

[Recorder](tapes.js) · [Integer referee](tapes.py) · [Census](tape-data/census.csv) · [Completed histograms](tape-data/completed.csv) · [Appointment controls](tape-data/controls.csv)

In the census, `ones` counts occupied junction-knocks, `closed` and `open` count positive runs, `zeros` and `ages` give their respective lengths summed, `max` and `longest` give the corresponding maxima, and `several` counts completed silences ended by more than one letter. In the control table `limit` means coordinate at least that value on the positive side and strictly below its negative on the other. All three schedules use the same junctions with 156 knocks of follow-up.

~~~sh
python3 -m growth.tapes
python3 -m unittest -v tests.test_tapes
node growth/tape-study.js /tmp/swirl-tapes
cmp growth/tape-data/census.csv /tmp/swirl-tapes/census.csv
cmp growth/tape-data/completed.csv /tmp/swirl-tapes/completed.csv
cmp growth/tape-data/controls.csv /tmp/swirl-tapes/controls.csv
~~~

The [cross-check](check.py) compares every recorded knock and seal through 96 across six worlds. It also compares all the predicted reports from three successive strips on each side with direct replay through 8,192. Use **Save plate** in the local player at 8,192 for the two images above. Keep the defaults and change only the radius for the second.
