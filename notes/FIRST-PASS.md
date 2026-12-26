# Swirl

[Play the opening game](../welcome/opening.md) · [Experiment catalogue](README.md) · [Mathematical notebook](NOTEBOOK.md)

**A game for two players.**

[**In Passing**](https://protonk.github.io/swirl/) · Seven pencils draw on four folded surfaces. Choose a name to bring one closer. The other three keep drawing underneath.

[How the page works](QUARTET.md) · [Animate with Reduce Motion enabled](https://protonk.github.io/swirl/?motion=on) · [Torus and Klein bottle](https://protonk.github.io/swirl/pencil.html) · [Tables and travellers](https://protonk.github.io/swirl/tables.html)

> Can I leave you something to read while I go on with my calculation?

Take two slips of paper. You write `(3, 5)`. I write `(5, 3)`. Keep the left and right places in order. On your own slip, replace the smaller number by the sum. Say the number you write. If the numbers agree, there is no move.

~~~text
you    (3, 5)  →  (8, 5)  →  (8, 13)  →  (21, 13)
me     (5, 3)  →  (5, 8)  →  (13, 8)  →  (13, 21)
~~~

We can say the same numbers forever. Now stop anywhere and **join** the slips. Add left to left and right to right. Play on the resulting slip.

If we both stopped just after saying eight, we've made `(13, 13)`. Neither of us can say another word.

## Leave a mark

Give me one more slip, `(1, 1)`. It can't make a single move. I'll join it to mine before my first addition. I now write ten. You carry on as before. Make as many additions as you like. So will I.

**Can you catch me at a bad moment and stop the game?**

[**Play together**](../figures/after-you/index.html?raw=1) · [Try it with a pencil](AFTER-YOU.md) · [Find another experiment](README.md) · [Papers](../papers/README.md)

Save the [single HTML file](../figures/after-you/index.html) and open it in a browser. Pass the screen between you. Each of us writes a secret word with slips of ones. Fold both letters. **You can still change either calculation.**

When we join, each of us keeps our own total. If the joint slip makes a move, we hear the same number. With that much I can read what you wrote and you can read what I wrote. Can we both get a letter through if we send the same word?

~~~sh
python3 -m swirl
~~~

The [rules and calculation](AFTER-YOU.md) give the price of a mark and a way to make the paper by joining two working slips. The [game](../swirl/after_you.py) keeps two integers on each slip. The [reader](../swirl/dido.py) gets a total and a reply. The [checks](../tests/test_after_you.py) can see both hands.

**Try taking away your total.** Remember the word you wrote. Keep every number we write together. [What did the other player say?](AFTER-YOU.md#i-know-what-i-wrote)

## Come at eight

> What can a succession of meetings accomplish that no participant in those meetings ever accomplishes?

You have three copies of `(3,5)` and one of `(5,3)`. I lay `(8,8)`. The first traveller to say eight sits there. When the second arrives, add both travellers and the table together. If they leave an equal pair, they have made the table for the next two.

**I’ll be waiting at 456.** From one number I can tell whether your first two travellers came the same way. Can I tell who sat down first?

[**Play together**](../figures/meetings.html?raw=1) · [Try it with a pencil](MEETINGS.md) · [Build the reader](MEETINGS-READER.md) · [Fable’s visit](../reports/fable-06/README.md)

Save the [single HTML file](../figures/meetings.html) and open it in a browser. Choose the arrivals, then cover the deal and pass the screen. In **Cut the tie**, give the table permission to divide the sum. Can you bring the same two slips back and send a third one away?

~~~sh
python3 -m swirl.meetings RLRLRR
~~~

**Take the tables away.** I can predict your twentieth word. I’ll need to hear the twenty-first to tell you which addition made it. [Ask me tomorrow](TOMORROW.md).

## Openwork

We arrive in the middle of it. Two travellers meet and a glazed triangle opens into four. Two of the pieces will come back. One goes on in gold.

[![Gold travellers crossing the gaps in a floor of triangular tables](../figures/openwork/openwork.jpg)](../figures/openwork/README.md)

**Watch the holes.** The floor is coming apart and the traffic is getting heavier.

Save the [single HTML file](../figures/openwork/index.html?raw=1) and open it in a browser. Let it drift, or choose **Field notes → Visit 55** to watch one table add. [How the floor was laid](../figures/openwork/README.md)

~~~sh
open figures/openwork/index.html
~~~

## The sixth ticket

> Can the clocks in a universe decide who meets next?

Dido works behind a door. Every time two clocks come apart, a ticket slips underneath. A punch means that one of them had to make an extra trip before they could go together. Here are her first five tickets.

~~~text
0   0   1   0   1
~~~

Alice says the road has never moved. Eve says it changed twice.

**Would you spend a penny on the next ticket?**

[**Take the sixth ticket**](../figures/three-clocks/index.html?raw=1) · [Play with three coins](UNIVERSE.md) · [Find another experiment](README.md) · [Papers](../papers/README.md)

Save the [single HTML file](../figures/three-clocks/index.html) and open it in a browser. It works offline. At the waiting door you get exactly what Dido gets. Lift the cover and try **all six pairs**. Watch the extra trip at A. Who comes to meet A afterwards?

### Make a world

We give three little clocks two roads, a desk and a receiver that nobody empties. A letter opens the receiver. Another one takes the reading. The return of a clock can throw a switch in the road and bring the waiting clock to the desk. After that we can leave them alone.

In one opening every ordered pair gets a turn. The clocks get home together. Something is still moving in the receiver.

~~~sh
python3 -m swirl.universe
python3 -m swirl.universe --opening=++- --trace --turns 3
python3 -m swirl.universe --tally
~~~

[The construction](UNIVERSE.md#open-the-cover) gives the switches, the appointment and the cost of using the same instrument again. [The post](../swirl/universe/post.py) runs until you stop asking for tickets. [The listener](../swirl/dido.py) gets no dates or names. [The checks](../tests/test_universe.py) can see both sides of the door.

**Give Dido a box.** Let her count all the punches once, when the box fills. With fifteen tickets she can always identify the road. Give her room for [one more](UNIVERSE.md#the-fifteenth-ticket).

[The experiment catalogue](README.md) follows the questions that got us here, from a lamp between cards to the mail that builds the road. [The mathematical notebook](NOTEBOOK.md) keeps the rules for clocks, observations and losses. [The reading room](../reading/README.md) keeps the editions.

## The first deal

> Which quantities can two inhabitants of a disordered system measure with an uncertainty that depends only on where they began and where they stopped?

Alice lays three cards under a cover, in order red, red, black. She uses the first card as a reference and turns on a lamp whenever the next card differs from the previous one. Dido, who sees only the lamp, writes `01`. She knows the last two cards have different colours. Exactly one is red. Exchange every red for black and she sees the same thing. She can settle a counting question without being able to name either card.

Alice and Dido live inside the experiment. A clock can tell them when to look. A lamp can give them a relation between things they cannot see. Their evidence is the sequence of replies they can take home. The investigator keeps the hidden cards to score the answer.

**Can Dido deal the cards for somebody else?** She has never seen a card. Give her a penny and let her try. [Take the next deal](../welcome/README.md) for a first conversation about Swirl, four counterfactuals and their worked answers.

[**Papers**](../papers/README.md) · Markdown texts, printable copies and a template for the next paper.

[**In plain sight**](../figures/in-plain-sight.md) · Take my queen, call my bluff, then split the search with a friend. Four interactive pictures and a print.

[**Do we see the same sky?**](../figures/starry-night/) · Press Play. Keep your eye on [the star you cannot see](../figures/starry-night/README.md#the-hidden-star).

[**Through one ant’s eyes**](https://protonk.github.io/swirl/sky/) · Take away the appointed star. Hold the screen to see one line. Let go to see what the other ants are carrying. [How we drew the sky](https://protonk.github.io/swirl/sky/#apology) · [The experiment](../figures/ant-sky/)

[**The other lightning rod**](../growth/DISCHARGE.md) · Watch two rods in São Paulo. Ask the house that missed. [Twelve prints](../growth/rod/two-calls.jpg) from a post where the ink plays.

[**The growing post**](../growth/README.md) · [Follow one letter](../growth/index.html). In [the pond](../growth/HOUSE.md) each house reads three visits and can change the road the next letter takes. In [the street](../growth/CALENDARS.md#two-witnesses-for-the-same-wrong-date) two clocks agree on the wrong date. Every further visit can go on confirming it.

## Try it on a million numbers

Keep Alice's tape fixed. Each time Dido gets three letters in a row, she marks the middle one if both neighbours say zero. How many marks would she make if each letter had one chance in ten of arriving?

~~~sh
python3 sampling.py --clock 20 --length 1000000 --keep 1 1/2 1/10 peak
printf '0\n1\n1\n0\n' | python3 sampling.py --input - --keep 1/2 --exact
~~~

The first command tries four delivery rates on one history. `peak` chooses the greatest predicted difference per triple from the free clock in the long run. The second tries your four numbers. Each reads the tape once, averages over every pattern of loss and writes CSV. [Bring your own tape, choose a different test, or work out the peak](SAMPLING.md).

Here we supply independent chances of delivery. In the post a delivery takes a road. We can use the sampler to ask what difference that makes.

## Three things to try with a pencil

**Back Where?** Set a covered hand to one of twelve marks and advance it by 6, 4 and 2. Dido records each tick by leg and hears whether each leg ends home or away. The hand crosses zero on the four and finishes that leg away from zero. Try starting at 3, 4 and 5. After the four, the hand reads 1, 2 and 3 respectively. All three walks finish where they began. Leave the hand in place and change the next lap to 8, 2, 2. Start 3 now ticks on the second leg and ends it away. Start 4 ticks on the first and lands home. Start 5 ticks on the first and ends it away. The cost of naming this mark was one choice of departure and one more lap. Even a known mark leaves a question about the penny on sheet 9. Flipping at the rim seam or at the hand seam gives the same final face on every fixed-row circuit. Hold the rim still and climb twelve rows. Only the hand goes round. Which question requires giving the player a new move? [Sheets 6a–9](../reading/cache/back-where.pdf#page=7)

**It hath no bottom.** Pay the dial 1, 1/2, 1/3 and 1/4 of a turn from zero. The fourth payment carries it from 11/6 to 25/12 turns. A penny flipped at every crossing has come back heads, with 1/12 of a turn already spent toward its next flip. The coda gives Alice a simpler schedule, six marks twice. Starting at heads on 2 or tails on 8 produces the same halfway report, heads. The next faces are tails and heads. One extra bit, which half the hand now occupies, settles what to do next. Page 4 builds memory into a deck. Reverse an initial packet of an alternating deck and interleave it with the rest in packet order. Every aligned pair contains one of each colour. Choosing ends by fresh fair tosses in the specified bottom-up deal makes the orientations independent and fair, so two players dealt alternate cards can each see fair tosses while their paired outcomes determine one another. Which of those relations can Dido still read if Alice sends only changes? [Half-turn, payments, deal and coda](../reading/cache/it-hath-no-bottom-coda.pdf)

**Landfall.** Mark 24 places on a circle. Walk from 4 to 8 in two forward moves, crossing zero once. The total is 28. A middle mark at 18 makes the payments 14 and 14. Moving it to 17 gives 13 and 15. In the book's multiplication walk, a single fixed ruler can make that exchange on successive moves and pass every comparison between halving arrivals forever. Our ruler bends upward at the middle of $9/8 \to 27/16 \to 81/64$. Count the wrap on the second move. The bent ruler pays $2/3$ then about $0.503258$ turns. Each ordinary payment is about $0.584963$. Which additional reading can a listener take before the two errors cancel? [Book at the pinned commit, introduction and first three papers](../reading/cache/landfall.pdf#page=3)

## Reproduce the first pass

From this directory, with Python 3.8 or later, run the experiments and the tests with these two commands.

~~~sh
python3 experiments.py
python3 -m unittest -v
~~~

The games live in [swirl/](../swirl/). Run one by name with `python3 -m swirl.pond`. [Dido](../swirl/dido.py) works from the evidence she receives. The [tests](../tests/README.md) can inspect the hidden histories too.

| Experiment | What the checks find |
| --- | --- |
| Cards, even window length $L>0$ | Paired red-count variance $1/4$, flash-count variance $L/8$. Independent fair cards give $L/4$ for each. |
| Ruler, any two stops | The payment error is the change in a fixed scale correction between the two stops. Its magnitude is at most $1/12$ turn. |
| Echoes, $m\ge1$ return intervals | Sharing one noisy reading at each join gives count variance $1/3$. Independent intervals with the same one-interval law give $m/3$. |
| Hyperbolic disks | Removing $k$ layers of width $\log 2$ leaves limiting area fraction $2^{-k}$. Homogeneous Poisson counts give the same mean fraction and variance proportional to area. |

The strongest recovery here is exact on **each** flash tape. Dido can report $(N_{\rm red}-L/2)^2$ for any window. Now let the lamp report only the **total** flashes. Both `R | RB` and `R | BB` are legal with a suitable pairing offset. Each gives one flash. Their squared discrepancies are 0 and 1. Telling Dido where the pairs start resolves the ambiguity.

The notebook gives the derivations, records for a second player, and the assumptions for estimating variance from one history. The reading room indexes the PDF editions and gives the cache commands. [Mathematical notebook](NOTEBOOK.md) · [Reading room](../reading/README.md) · [Reading reports](../reports/README.md)

## The eighth bird

**Can an observer establish that information crossed a boundary without establishing where it crossed?** Place seven birds four metres from Dido and Alice eight metres away. Move just one bird, R, to the point halfway between Alice and Dido. Each named bird keeps its initial probability of being heard by Dido. R now has access to Alice under the seven-neighbour rule.

In the closed arrangement, 6.98 mm of transverse travel in the direction of Alice’s turn can rule out the seven-neighbour machine in one model step. Open the relay and two histories give exactly the same flight. R copies Alice. Dido then copies R in one history and Alice in the other. Every position and velocity still agrees after each of nine draws. With only Dido's endpoints, even the first recipient of Alice's signal can be ambiguous. A contact bit armed before release separates the two films. If Dido took all nine moves, no relay had time to hear Alice. A tilted move then establishes direct contact.

The usual experiment command includes the birds. Run `python3 -m swirl.eighth_bird` for the replays and distance, rank and relay trials alone. The proof covers all nine-draw schedules. A three-step counterexample suggests searching for the earliest loss of isolation. The collision suggests cueing Alice to change heading between the two listens. [Pencil game and diagram](NOTEBOOK.md#d-the-eighth-bird) · [Reading notes](../reading/README.md#7-spatial-anisotropy-in-wild-starlings)

## What can Dido know about a prime?

Five flashes on five successive cards leave two possible red counts, 2 and 3. Dido can say the count is prime. On a twelve-mark dial, put three pointers at 0, 3 and 1. Let Alice multiply all their positions by a secret integer, then double on a printed instruction. If the first two pointers meet on the double, their merger can tell Dido that Alice's earlier integer was even.

Try secret instructions 2 and 14. Every pointer takes exactly the same journey. From the two frames of pair comparisons, Dido can prove the first integer contained exactly one factor of 2 and no factor of 3. If promised a prime power she can name the integer. Withdraw the promise and even the complete film leaves the factor 7 undecided. Run `python3 -m swirl.prime_history` to replay the hands, the dials and the extra comparisons. [Pencil games, proofs and decoders](NOTEBOOK.md#e-what-can-dido-know-about-a-prime)

## A penny at the join

Cover the rate of the echo clock. Alice sends three interval counts, `0, 0, 3`. Dido can name one join where Alice must have read the clock twice. Add a fourth count, `1`, and Dido can show a friend two blocks of equal length whose totals differ by four.

Now let a penny decide when to ask for a second reading. With $d$ pennies Alice can match the probabilities of **every** ordered record through $d+1$ intervals of independent switching. Her total counting error stays bounded however long she runs. Give Dido a choice of when to listen. How much can she learn from two counts separated by a wait? What if the post loses half the letters and removes the dates?

Run `python3 -m swirl.echo_joins` for the first gaps of four, the listening schedule and the undated mail. [Pencil game and proofs](NOTEBOOK.md#f-a-penny-at-the-join) · [Next experiment](NOTEBOOK.md#next-experiment)
