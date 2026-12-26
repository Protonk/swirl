# Take the next deal

This deal uses a lamp and a deck of cards. The [opening game](opening.md) uses two slips of paper.

You can [watch the arithmetic one move at a time](https://protonk.github.io/swirl/busy/) or [steer a game without taking a turn](STEER.md).

Alice covers the cards. At every knock she slides one card past its predecessor. The lamp lights if the colours differ. You are Dido. You get

~~~text
knock    1 2 3 4 5 6
lamp     0 1 1 1 0 1
~~~

Behind the cover Alice either tosses a fair coin for each card or deals independent fair pairs `RB` and `BR`. In the second game you might have joined at either place in a pair, with equal chances. She keeps her choice of game to herself.

**Can you take Alice's place for the next player?** You have a penny, a supply of cards with red on one side and black on the other, and a second lamp wired like the first. You can set the penny and turn it over. No tossing. Count off a fixed number of reports to get started. Issue your first card on the last of those knocks and one card on every knock thereafter. The next player gets the comparisons on the new deck and the corresponding knocks.

Use one rule that works for either deal. For every length your new deck must have the right probabilities for whole strings of cards. Can your listener do it again? How many knocks does each generation cost?

[Worked answer to the lamp deal](../papers/dido-deals/dido-deals.md)

## Four counterfactuals

The worked answers are papers. Read the Markdown here or find the [print copies](../papers/README.md). When playing with Adam, try giving him the first consequence you can defend. He may take away something you used. When playing alone, work the example in the answer and try to break it. If a proposed universe won't run, show the two instructions that collide and run a nearby one that will.

1. **What would a star look like in a universe where P = NP everywhere?** Keep it quiet for three minutes. Make the penny in Dido's hand out of the same stuff. What is the least Alice has to change to give Dido the other face? [Three minutes exactly](../papers/three-minutes-exactly/three-minutes-exactly.md) · [The price of turning a penny](../papers/turn-a-penny-for-five-cents/turn-a-penny-for-five-cents.md) · [May I spend it?](../papers/may-i-spend-the-penny/may-i-spend-the-penny.md)
2. **Suppose every parameter could be identified. Would every experiment have a unique explanation?** BIDDER's watcher hears `1, −1`. The evaluator has put down the pencil. Can she certify that all later reports will be zero? [The two children of 342](../papers/the-two-children-of-342/the-two-children-of-342.md)
3. **Suppose a machine could always be detected by counting words in its output.** Give Dido the binary spellings of `2, 6, 10, 14, …` run together. Which word will expose the machine? What would have to go wrong with Copeland–Erdős? [The address of a zero](../papers/the-address-of-a-zero/the-address-of-a-zero.md)
4. **Suppose every machine could find out whether any machine would stop. Could we still build the machines we build here?** Let the answer operate a switch. Then try making a machine that issues only correct certificates, using integers for everything, including its own address. [Gödel and Turing at the same bench](../papers/godel-and-turing-at-the-same-bench/godel-and-turing-at-the-same-bench.md) · [What can one bit from outside do?](../papers/whose-turn-is-it/whose-turn-is-it.md)

Run `python3 -m swirl.counterfactuals` from the Swirl root for the investigator's reveal. [The grain checks](../tests/test_grains.py) try every start on rows and rings of 1–6 grains for 1–4 knocks with at most 12 starting bits, every push word on the rows and all $2^{19}$ one-knock settings of each penny apparatus.

[The other finite checks](../tests/test_counterfactuals.py) follow both deals through every possible generation starting with 2–12 reports and try both penny faces for every first halt through 64 pairs, including silence through the bound. They compare BIDDER's three rows through height six, exchange siblings at depths 1–8 and test both controllers on every positive integer split of 28 and 29. The proofs in the answers cover the infinite questions.

## Who carries the one?

Print the same integers $2,6,10,14,\ldots$ in decimal. At each knock give Dido a digit and its nine's complement. The two printers agree to make nine, except that the second may pay one less **once**, at the end of 10, 30, 50, … . No last opportunity is announced.

Dido must issue the exact sum from left to right, units digit first. Each digit must eventually be issued and the ink is permanent. Would you take the job? Try changing just one convention about how a decimal may end. [Turn the page](../papers/who-carries-the-one/who-carries-the-one.md) · [Replay the columns](../swirl/carries.py)

## What time is the goat?

Alice runs a game show. Dido has replaced its clock. The waiting times have the same distribution. Each door opens as often as before. Anyone who always switches still wins with probability two thirds. Alice refuses to pay.

You get one question before you rule. Save it. Now let the show charge one penny to switch for a dollar prize. Door C opens on the first knock. Would you spend the penny? [Visit three studios](../papers/what-time-is-the-goat/what-time-is-the-goat.md) · [Run the clocks](../swirl/monty.py)

## Eight ticks and no bell

You hear every change on a ring of switches and a bell at just one of them. Alice made the ring out of three pieces. Can you tell whether their ends all agreed when she joined them? [Take a seat at the join](one-bit/README.md) and try the same record one switch over.

## Leave somebody a turn

Swirl asks what a universe must allow if one of its inhabitants is to build a universe in turn. The next player should be able to check something you got wrong. Leave them a public record, the move they can make and a question you haven't answered for them. Keep your prediction and the evidence for it separately.

For example, put the lamp back under the cover between flashes. Take away the knocks. How will your listener know that a zero has happened?
