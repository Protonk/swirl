# What Time Is the Goat?

**Abstract.** Monty opens the same door on three shows. In each, switching wins two games in three. A contestant who switches only on the first knock can win a third of the time, five ninths of the time or every time.

> Door C opens on the first knock. Would you pay a penny to switch?

The prize is a dollar. You have A. One door, chosen uniformly from A, B and C, hides the prize. The other two hide goats. Monty always opens a door you did not choose, shows you a goat and offers you the other closed door. You pay the penny only if you switch, win or lose. Play for expected money.

A switch wins precisely the plays a stay loses. So the accountant can enter two thirds in the book before we tell Monty how to choose between two goats.

Can the accountant enter the same figure on the page for C? Suppose Monty opens C with probability $q$ when you hold the prize. He must open C when B wins and cannot when C wins. The page contains switch wins and losses in the ratio $1:q$.

## Hire a clock

Alice now settles the choice. She privately tries B or C with equal chances. If she finds a goat, Monty will open there. Otherwise he will open the other. She also draws a ticket numbered 0, 1 or 2 with equal chances. Prize, probe and ticket are independent. Repeat afresh each play.

Monty opens on the first knock unless told to wait for the second. Each studio gets the same draws.

* One waits if Alice found the prize on her probe.
* Two waits if the ticket reads zero.
* Three waits if the prize is behind A.

The contestant knows the studio, sees the door and hears the knocks before deciding. The prize is shown afterward.

Here are all the ways C can open, equally likely. Each row has three tickets.

~~~text
prize   probe   switch     One       Two        Three
  A       C      loses     early     by ticket  late
  B       C      wins      early     by ticket  early
  B       B      wins      late      by ticket  early
~~~

Each studio puts six tickets on the early page for C and three on the late page. Exchange B and C to finish the book. Try spending the penny now.

<!-- page break -->

## A complaint about the clock

On the early page for C, switching wins three of six in One, four of six in Two and six of six in Three. Keep the penny in One. Spend it in Two and Three. On the late page the respective counts are three, two and zero out of three.

A player who switches early and stays late collects three, five or nine wins per nine plays in the table. Both doors give the same proportions. Cover the studio names and every record of doors and knocks up to the offer has exactly the same probability in all three shows.

Alice orders a replacement clock. The prize and the door to open must stand. Before the first knock Dido learns which door will open. Give her a fresh independent fair die. She can reproduce the law of the record up to the offer by waiting on faces 1 and 2.

Let the customer see the prize as well. For any fixed door Dido's die gives the same chance of waiting at either possible prize location. Only Two can sign for that.

**Send one bit.** Alice tells Dido whether A holds the prize. Then the customer names one studio, independently of the draws. All this happens before the first knock. No other information reaches Dido.

* In One, open early if A wins. Otherwise wait on half the faces. With the prize off A, the door is forced and the private probe hit the prize half the time.
* In Two, wait on faces 1 and 2.
* In Three, wait precisely when A wins.

The price for all three is one bit. The name of the probe also costs one bit. It gives One its actual clock because the probe found the prize exactly when its name differs from the opened door. But look at the first two rows for C. The probe says C in both. Three needs opposite answers.

**Keep a sealed copy of the draws.** Now the customer wants the knock on that very play. Alice must send her message before the studio is named. The three rows have distinct answers for One and Three together. Each row splits again according to whether the ticket is zero. Six messages are necessary even when C is fixed. Send the row and the zero flag. The same code works at B with the letters exchanged.

Lose the die. Tear up the sealed copy. Nobody gets another draw. Ask again for the right law of the door, knock and prize in whichever single studio the customer names. Can you get by with five messages?

<!-- page break -->

## Two wrong clocks and a penny

Fix the door. The three tickets with the prize at A need two messages because Two must sometimes wait. They cannot share a message with any of the six tickets off A, by Three.

Among those six, One must wait three times and Two must wait twice. Two messages could only split the six into threes to meet the first demand. Then the second demand is impossible. Three more messages are necessary.

Six builders took this order. They all delivered five-message clocks. Ask One and Two to run together on the same draw. Here are the counts off A at either fixed door.

~~~text
                       both late    One only    Two only    neither
Alice                      1           2           1           2
Four builders              0           3           2           1
Two builders               2           1           0           3
~~~

Each builder can spend one message per occupied column, besides the two reserved for A. Every single studio passes. On all six machines the pair One and Two fails. Require this pair as well as all three single orders. Now all four columns must be occupied, and Three still keeps the two messages for A separate. We are back to six messages.

Now take one machine from each group. Toss a fresh fair penny in private before each play. Alice and Dido both see it and use it to select the machine at both ends of the wire. The customer never sees it.

The last two rows average to the first. On A both machines already give the right counts, and the prize fixes Three. **The mixture gives the entire law of all three clocks together.** Show the customer the penny and compare with an independent toss on Alice's show. Sorting the book by face recovers the two wrong rows.

Try giving the penny to Dido alone. Alice can send just four messages, the answers to “A?” and “ticket zero?” Dido reads Three and Two straight off. For One she waits on heads if the prize is off A. Conditional on prize and door, that toss has exactly the independence from the ticket that the old probe had.

Could she do it with three messages? At a fixed door, Three keeps the messages for A separate from those off A. On each side Two must wait one time in three. With a single message and one fair toss Dido can wait never, half the time or always. She needs two messages on each side.

## Sources

[Richard Gill, *The Monty Hall Problem is not a Probability Puzzle*, propositions 1–3](https://pub.math.leidenuniv.nl/~gillrd/essential_MHP.html) gives the classical distinction and reproduces the question from Marilyn vos Savant's column. The clocks are ours. Run `python3 -m swirl.monty` and `python3 reports/monty-01/bench.py` for the 18 draws, [submitted clocks](../../reports/monty-01/again/README.md) and 15 pairings.
