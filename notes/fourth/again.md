# Let this one go

[Try it](https://protonk.github.io/swirl/fourth/) · [One offline file](../../site/fourth/index.html)

Start with **Pass this offer**. When the cards come back, try **Spend it anyway**. Let Dido move twice. Repeat with the other slip turned over. Both deals are printed for the player. Dido gets only her own marks. Your last three cards and the shortcut that recognizes their return are for playing the example. The traveller's offer comes from the reader below.

[One remembered bit](README.md) let a traveller find the original meeting and stop. To pass it up, give the traveller the very same two tests on each completed move. Change what can be kept.

* Keep the first single mark. If it was **twos**, look for twos, threes, blank in succession. If it was **threes**, look for threes, twos, blank. The first single itself can begin the run.
* On the threes route put a token face up. Turn it over at every receipt bearing **both** marks. While it is face down, pass everything. A double mark also interrupts any run of singles.
* Offer at the blank that completes a run. Spend the quiet slip if you accept. If you move again, you give up that offer. Keep the first kind and the face of the token.

A traveller can always decline, or stop with an offer and wait for the operand. The quiet slip can arrive from an independent supplier. No one learns of its future arrival in advance. If the traveller never makes another move or never accepts, there is no promise of delivery.

## Try to do without the token

The right traveller starts with (8,5). The first single is threes. Three times the same marks come back to the door. These are the examiner's numbers.

| Calls made | Last three receipts | Token | Spend (11,11) here and get |
| ---: | --- | --- | --- |
| 4 | threes · twos · blank | Up | (66,45) |
| 16 | threes · twos · blank | Down | (17722,10957) |
| 28 | threes · twos · blank | Up | (5702898,3524589) |

On the first and last lines both entries divide by three. On the middle line neither does. The marks for the **whole twelve calls** have repeated. Division by three hides whether a positive remainder was one or two. In the middle pair the entries before adding eleven leave two over, where the other two pairs leave one.

Let the left traveller start at (5,8) and take the first meeting, bringing (99,60). Both really said 34. Ignore the token at the middle meeting. Dido gets 28838 then 46659. Only twos, then only threes. She reports disagreement.

My first attempt to exhibit this error used (8,5) on the left. It brought (60,99). Same first call of 28838. Now the next is 46620 and Dido is right by accident. The [test](../../tests/test_fourth.py) keeps both.

Another unsuccessful attempt turned a token at every triple and accepted a blank after the opposite single mark when the token was up. It would accept the thirteenth call of the threes traveller, 4181. The two preceding calls were 1597 and 2584, a blank and twos. With eleven added, (2595,4192) has neither common divisor. Checking the whole order matters.

## Who counts?

The token is a little clock. A particular arithmetic accomplishment advances it. Two travellers can disagree about how often that has happened. Either can stop advancing it. The installer supplied that response, a record of the first kind, the means to recognize the sequence, and the original two marks. A traveller has to be there to see them. [Starting five moves late](README.md#when-a-late-hand-can-never-catch-up) can be irreparable.

For these openings only, an examiner can predict the offers.

| Actual third call | Offers if all previous ones were declined |
| --- | --- |
| 33 | 4, 16, 28, 40, … |
| 34 | 4, 28, 52, 76, … |

The [Lean reader](../../formal/Swirl/Renew.lean) takes a memory state and a completed card. The printed [transition table](receipts.json) has one row per memory, and columns for blank, twos, threes and both. Each entry gives the next memory and whether to offer. Neither the call number nor the private slip is an argument of that table.

For the proof, keep the smaller and larger entries modulo six alongside the reader. Each move carries (small, large) to (large, small + large) modulo six. This gives exactly the same marks as the actual slip. The combined state after the first offer repeats after 24 more moves on every opening. Checking the intervening states and using induction gives the two progressions above. A new opportunity is always within 24 **completed moves**. This gives no deadline.

### What did freedom to decline cost?

On the 34 route alone, four memory states suffice. Seek threes, have threes, have threes then twos, or token turned. [Luna's check](bound.py) rules out three or fewer **for this order**. Use just the two marks on each completed call. Require an offer at the old first opportunity and infinitely many later offers if all are declined. Each must leave both entries divisible by three without leaving both even. For this opening no other call through ten fits.

| States | Transition tables | Can safely offer at the first opportunity | Can also keep offering |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 |
| 2 | 256 | 0 | 0 |
| 3 | 531441 | 3936 | 0 |

With $s$ states, enumerate $s^{4s}$ possible deterministic updates. A pair of state and card cannot offer if it ever occurs at a forbidden moment. At least one safe pair must recur on the eventual cycle. The examiner follows both the reader and the 24 possible positions in the repeated input until that pair of states repeats. Even a safe offer seen only in the initial stretch cannot help. The four-state witness starts in the threes branch. The combined reader has eight states including its empty start. We haven't established a minimum for both routes together.

## Can they always hand Dido a live slip?

They may accept on entirely different occasions. Then they take the old left exit move, any independent detours, the common join and any further detours. A balanced join would leave Dido with no move. We need more than divisibility.

Here is Sol's [gap argument](../../formal/Swirl/RoadGap.lean). Let $n$ count moves before the quiet addition, $m$ count solo moves after it and before the common join, $d=n+m-4$. Only the proof uses those counts. Write $F_0=0,F_1=1$ and $G_0=20,G_1=33$. In both sequences add the last two to obtain the next. Write $b=0$ for a 33 and $b=1$ for a 34. With quiet addition $(c,c)$ the absolute difference between the entries at the common join is

$$G_d+bF_{d+1}+cF_m.$$

A move carries (gap, smaller entry) to (smaller entry, their sum). The quiet addition increases the smaller entry by $c$ while preserving the gap. This gives the formula by addition. The gap lies between $G_d$ inclusive and $G_{d+1}$ exclusive. For the upper bound compare the starting values 21 and 45 of $G_d+F_{d+1}+11F_d$ with 33 and 53 of $G_{d+1}$. Strict inequalities persist. Different totals cannot give equal gaps.

At equal totals $d$ is positive because the left exit has a move. For an early meeting $m=d$. For a later meeting $m+7\le d$, so $11F_m<F_d$. Thus early additions of $5F_d$ or $11F_d$ stay apart from each other and all late additions even allowing the family difference $F_{d+1}\le 2F_d$. Two late meetings of different families also stay apart.

For the same family equality would require $5F_m=11F_q$ with $m\ge1$ on the left. For $q\ge2$ the right-hand value falls strictly between $5F_{q+1}$ and $5F_{q+2}$ since $F_{q+1}\le2F_q$ and $F_{q+2}\ge(5/2)F_q$. For $q=0,1$ it is zero or eleven. Neither works.

[The delivery theorem](../../formal/Swirl/FreeRoad.lean) combines this with the [unchanged listener](../occasion/README.md). Every allowed pair of acceptances leaves a live delivery for all independent finite detours. The travellers never compare gaps.

## Replay

~~~sh
python3 notes/fourth/roam.py
python3 notes/fourth/bound.py
python3 -m unittest tests.test_fourth
python3 formal/check.py
~~~

[The survey](roam.py) checks the four possible openings per side, zero through three declined offers per side and 0, 1 or 17 detours independently on the three stretches. All 6,912 deals answer correctly. Lean proves the unbounded case.

**Who made the double mark a single event?** Give the two divisibility tests separate journeys back. What would entitle the traveller to turn the token over?
