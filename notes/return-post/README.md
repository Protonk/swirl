# What did it cost Alice to say 1800?

**Prediction before testing.** Two opposite returns from 195 should be able to make a table at 500. I expected to need a rule keeping the visitor away until then. My second prediction was that even an early visitor could leave Alice's own 1800 dependent on both 195s.

Run from the repository root.

~~~sh
python3 notes/return-post/replay.py
python3 -m notes.return-post.spare
python3 -m unittest tests.test_return_post tests.test_third_mark
~~~

## The first meeting is optional

Give Alice $(110,85)$, $(85,110)$ and a visitor $(500,300)$. Only the visitor is stopped. [The replay](replay.py) first keeps the visitor out of reach, checks all six orders in which the first two slips can make their two moves apiece, then admits the visitor. Next it leaves all three slips available and plays these two histories.

| After 195, 305, 195, 305 | First join | Second join | After saying 1800 |
|---|---|---|---|
| Meet each other | $(305,195)+(195,305)=(500,500)$ | $(500,500)+(500,300)=(1000,800)$ | $(1000,1800)$ |
| Meet the visitor | $(305,195)+(500,300)=(805,495)$ | $(805,495)+(195,305)=(1000,800)$ | $(1000,1800)$ |

Two stopped slips may join even when the result is unequal. Requiring their join to be a table would remove the second history. The [two-slip proof](../../formal/Swirl/ReturnPost.lean) gives the necessary moves when the visitor is withheld. A description of a slip is never an operand.

## The second addition is necessary

The [proof for unrestricted order](../../formal/Swirl/Before.lean) permits **any number** of each of the three opening slips. For each slip the proof keeps a lower bound on the 195 calls required to reach it. An ordinary move can raise this bound by at most one, and only when it says 195. A join cannot raise the combined bound. A slip over 1800 can be ignored since its total cannot decrease. Every slip of total 1800 requires at least two earlier 195s. Each spends a different original. No one needs to count the opening stock or hear those earlier calls.

The claim concerns Alice making an addition in this arrangement. A description of 1800 could return twice. Let a ready-made $(1000,800)$ enter and she can make 1800 without a single 195. No operation forces her to go on.

## Choosing the next zero

[Give Alice the visitor after the returns meet](spare.py). One return of each kind lets her say 1800 and 2800. Two left returns give 1800 and 2710. Two right returns give a stopped result instead. In the two speaking cases the two parity marks agree. If I get to send one stopped spare to make the next even call possible, I must send $(3,5)$ in the first case and $(5,3)$ in the second.

The [one-spare proof](../../formal/Swirl/MoreZero.lean) also tests a change of reach. Give Alice access to the second spare after her first join and I can always send $(3,5)$. Can Alice make a further distinction **after** accepting that help, from what remains?
