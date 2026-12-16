# One bell, two observers

The short trip in the post takes four knocks. The long one takes six.

Ring a bell every four knocks. It takes six knocks to make a reading. Alice finishes one when the bell rings. Dido begins one.

[Listen at the bell](tapes.html#bell). Leave it at 52. Alice has seen mail once in the last six knocks. Choose **After Dido reports**.

~~~text
knock    46 47 48 49 50 51  |  52 53 54 55 56 57
mail      1  0  0  0  0  0  |   1  0  1  0  1  0
         Alice closes at 52    Dido closes at 58
~~~

A lamp flashes if at least half the knocks carried mail. Either observer may turn a penny to heads on a flash. Leave it there.

Give Dido two knocks to get ready after the bell. Now both observers deliver their reports at the same time. Open **Check the whole run**.

What happened to the penny?

## The deal

Use the [two travelling groups](TAPES.md#two-appointments) from the open post, side four, seed four, straight launch, opening 80. The 24 entrances share a lamp. Several letters present at once occupy one knock. The observers have no part in routing the mail.

The first visit is knock 0. Take the 521 occupancy bits through knock 520. **Did any six consecutive knocks contain at least three ones?** The investigator can try all 516 starts, 0 through 515. The two observers get 129 comparisons apiece. Try all four possible phases of the bell.

* A bell at $b$ rings just before knock $b$. Alice's reading covers $b-6$ through $b-1$.
* Dido's reading covers $b$ through $b+5$. At $b+6$ she can finally spend the bit. The next bell has already rung.
* Count only readings wholly inside the tape. The clock runs throughout. In the delay control a bell can precede first contact and still initiate a reading inside the tape.

Give the players only the comparison bits and a signal when the last scheduled reading has closed. Heads settles the question immediately. Tails must wait. The penny is the players' memory. The instrument also owes them the clock and the ability to finish overlapping readings. The player shows the investigator's view, including the boxes that make each bit.

## Two witnesses and a quiet neighbour

Use phase zero. Here are the complete lists of positive readings, in local time.

| Junction | All qualifying starts | Alice reports at | Dido reports at |
|---|---|---|---|
| $(650,0,3)$ | 51, 52, 491, 492 | — | 58, 498 |
| $(654,0,3)$ | 29, 30 | 36 | — |
| $(650,-1,-2)$ | — | — | — |

Alice hears exactly the same 129 replies at the first and third junctions. Dido hears exactly the same 129 at the second and third. Keeping every reply would leave each of them in trouble.

Changing the phase exchanges their difficulties. The first junction lights for starts congruent to 3 or 0 modulo four. The second lights for 1 or 2. A single reader on any one of those four schedules must miss one junction.

## Why a flash is worth two

A fact about the mail does some work here. On the right every occupied knock is even on the local clock. On the left no six consecutive knocks qualify. These are [finite checks](../tests/test_exposures.py) of every junction in the two strips. The [translated returns](ROOM.md#what-stays-together) repeat their tapes farther out.

Take an even knock $e$. The windows beginning at $e-1$ and $e$ contain the same three even places, $e,e+2,e+4$. They agree. The two unpaired starts at the edges of our record, 0 and 515, are quiet in both strips.

Alice reads one start in four. Dido reads the start two places farther round that clock, since six leaves two on division by four. Between them they read every other start. **Exactly one of each agreeing pair reaches the observers.**

The penny settles existence. Give them a counter and twice the number of flashes counts every qualifying window. Give them dates and they can [name the starts](../swirl/dido.py) as well. Subtract six from the date of a flash. If the start is odd, include its successor. If even, include its predecessor. The receipt at 58 recovers a reading that would have finished at 57.

The last occupied knock in these strips is 514. Even allowing a start before first contact adds no positive window. Here the finite trial settles the question for the entire passage.

## Make their answers punctual

Delay Dido's opening by a fixed number of knocks after each bell. Keep the width, threshold, first contact and mail fixed. Each row below covers the same 136 junctions at all four phases. Of the 544 trials, 32 contain a qualifying window.

| Dido waits | Alice alone flashes | Dido alone flashes | Both flash | Both miss a positive trial | Total flashes | Wrong doubled counts |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 6 | 6 | 20 | 0 | 460 | 0 |
| 1 | 3 | 3 | 23 | 3 | 460 | 8 |
| 2 | 0 | 0 | 26 | 6 | 460 | 16 |
| 3 | 3 | 3 | 23 | 3 | 460 | 8 |

At delay two, the reading Dido begins at 54 is precisely the one Alice will deliver at 60. This happens at every appointment. Two copies of a dark reply buy very little.

The column of 460s understates the agreement. At each junction put Alice's four dated tapes in one envelope and Dido's in another. Omit the phase labels and shuffle the two packets independently. A delay of one gives Dido at phase zero the entire tape she used to have at phase one, down to the dates of the zeros. The same shift takes one to two, two to three and three to zero. Alice keeps her tapes.

**Give somebody both envelopes. They cannot tell which row we ran.** To tell what the penny did, keep track of which tapes belonged together.

[Meet me at the bell](reunion.html) lets Dido delay delivery of a finished bit. [The field notes](REUNION.md) follow the difference all the way to a second receiver.

## Two ways to lose the result

**Hold the exits fixed at opening.** Keep the same addresses and 521 knocks from each first arrival. The first arrival dates [agree](ROOM.md#the-first-letter). With zero delay the penny still gives every verdict correctly. Doubling the number of flashes gives 20 wrong counts. And all 15 junctions that qualify are now on the left. In the local post all eight were on the right. This comparison covers the two recorded strips only.

**Come nearer home.** Choose $(-24,3,0)$ in the local post. Its first visitor arrives 409 knocks after opening. In the next table the clock has been reset on that visitor.

~~~text
knock    91 92 93 94 95 96 97 98
mail      0  1  0  0  1  0  1  0
~~~

Only the window starting at 92 qualifies in the trial. At phase one with no delay, Alice closes the window starting at 91 and Dido opens the one starting at 93. Each sees two occupied knocks. Together their readings include every knock from 91 through 98.

Both bring home tails.

## Where the bell came from

The bench question came from *What did the lamp miss?* in the Landfall conversation with Astra Dot. Wrap the residual $\log_2(1+m)-m$ from [Landfall §0, p. 2](https://adampunk.com/documents/landfall.pdf#page=2) around a dial. Its height joins at the seam. Its slope jumps. Engrave the two limiting slopes on the case. Keep the first 512 Fourier harmonics of the slope at full strength. Gibbs excursions of this instrument can carry its reading outside the marks.

One old tick is 1/512 turn. Ring every half tick. Compare the **mean** reading over an angular exposure with the marks. The instrument stays installed in steady operation from before the first exposure through the last receipt. The [interval calculation](gibbs.py) covers every angular offset for the guarantees below.

| Width in old ticks | Closing at the bell |
|---:|---|
| ½ | Guaranteed flash |
| 1 | Guaranteed flash |
| 1¼ | All 1,024 replies dark at offset ⅜ |
| 1½ | Guaranteed flash |

At width 1¼, opening at the bell instead shifts the receipt by a quarter tick modulo half a tick. That observer can miss at offset ⅛. Together they clear a mark by more than 0.0068 for every offset. At offset ⅜ doubling the width to 2½ gives the closing observer exactly one flash. Its first half finishes between bells.

The alternative instrument averages every cutoff from 0 through 512. Its kernel is the squared magnitude of the sum of the 513 unit harmonics numbered 0 through 512, divided by 513. Expanding the square gives each mode its fraction of appearances among the cutoffs. The kernel is nonnegative and integrates to one, so every reading stays inside the marks.

The dial and the post share one timing fact. The exposure takes an odd number of half bell periods. Finishing and starting at the same bell interlace the reports. What makes those reports sufficient has to be earned again in each place.

## Replay

~~~sh
python3 -m growth.exposures
python3 -m growth.gibbs
python3 -m unittest -v tests.test_exposures
~~~

The [Python referee](exposures.py) accepts one occupancy bit at a time. The [browser](exposures.js) counts directly on the [recorded mail](tapes.js). With Node and Rust installed, `python3 -m growth.check` compares their qualifying windows, receipt dates at zero delay and scores at all four delays.
