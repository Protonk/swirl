# In plain sight

[Open the four pictures](bluff.html) · [Full-size print](in-plain-sight.jpg)

If you’re reading this on GitHub, download the HTML file and open it in a browser. The whole show runs offline. Try a capture before reading on.

![After Black takes the queen, 53 of 53,160 lines end in mate and one first move forces it. After Black takes the knight, 3 of 41,454 lines end in mate and none forces it.](in-plain-sight.jpg)

## I’ll show you everything I played

Watch the shuffle as slowly as you like. Now tell me which possibilities I worked through before I bet.

**Chess.** Play 1. e4 e5 2. Nf3 Nc6 3. Bc4 d6 4. Nc3 Bg4 5. Nxe5. Suppose White plays for the chance that Black will grab the queen. After 5…Bxd1 White has 40 first moves. Only 6. Bxf7+ guarantees mate on the next turn. Black must play Ke7 and White has Nd5#. After 5…Nxe5 White can still *show* you a mate. Play 6. Qf3 Nc6 7. Qxf7#. Let Black choose. Of 41 replies to Qf3, 38 escape this fate, including Nxf3+. All the other White first moves have escapes too.

**Poker.** Play the river of Omaha high with both hands exposed. A♠ K♠ Q♠ Q♥ 3♦ are on the table. I have J♠ 9♠ 8♦ 4♥. You have J♥ 10♦ 3♣ Q♣. Each of our six pairs combines with ten board triples. I bet my flush knowing that it loses. You can check fifty legal hands, find a straight and give up. Turn the search around. The same allowance now finds queens full of threes. Only the pair 3♣ Q♣ can beat me.

The common wager is on **where somebody else will stop looking**. In chess I invite a capture. In poker I invite a fold. A bluff here means deliberately inviting an error I think you will make. The score tells us what happens if you oblige. It cannot establish anyone’s intentions. Ordinary poker has the further possibility that I hold cards you haven’t seen.

Each little tree closes under exhaustive search. For a growing example, give an opponent d binary choices and allow me to test a proposed defence only by trying a complete route. A fixed budget below 2ᵈ cannot certify “every route loses” on arbitrary payoff tables. On the transcript of all losses, one untested route can still be assigned either answer. A proof that connects the entries changes what I can certify. This argument by itself gives no lower bound for algorithms that exploit the rules of chess.

## Let’s split the work

The queen capture has one forcing first move in forty. The deal has one winning pair in six. In either case split the list in half. Two friends must each search a uniformly assigned half. They can’t consult each other during the search. Each friend alone has a half chance. How often do both fail?

* Toss separately and they miss together one time in four.
* Share a toss and take the same half and they miss together one time in two.
* Share a toss and take opposite halves and they always find the answer between them.

If both friends must have fair assignments and they must never miss together, the two individual miss events each have probability one half and are disjoint. They exhaust the possibilities. Each assignment tells you the other’s. A standing division of labour would suffice for coverage alone. Even a public toss works for the fair split. Now give a customer the right to sort by face.

## A wager on the wire

Keep the exact five-symbol tables from builders [03](../reports/monty-01/again/replies/03.md#missing) and [05](../reports/monty-01/again/replies/05.md#missing), including their symbol names. Choose a sender and a decoder before drawing a slip, independently of it. In [the studios](../reports/monty-01/again/README.md) condition on prize C and door B. The six equally likely slips are CB0, CB1, CB2, CC0, CC1, CC2. The customer sees the two knocks and can settle this wager.

| Sender → decoder | Both late | One alone | Two alone | Neither | Net over six |
| --- | ---: | ---: | ---: | ---: | ---: |
| Customer earns | −1 | +2 | −3 | 0 | |
| Original | 1 | 2 | 1 | 2 | 0 |
| 03 → 03 | 0 | 3 | 2 | 1 | 0 |
| 05 → 05 | 2 | 1 | 0 | 3 | 0 |
| 03 → 05 | 3 | 2 | 0 | 1 | 1 |
| 05 → 03 | 0 | 2 | 1 | 3 | 1 |

**The expected payment per play in this slice is the probability of a mismatch divided by six.** Each crossed row pays one over six and either matched row pays zero. This holds under any mixture of the four rows. No assumption of fair tosses is needed.

Matching the original law forces the ends to agree almost surely. Their two possible joint delays, zero and two per six, must average to one. So each matching table must run half the time. Those two requirements pin down the joint choice. A fresh private fair penny implements it. The [full count](../reports/monty-01/again/README.md#one-more-move-by-the-facilitator) checks sufficiency over every prize, door and studio. The same wager still pays zero if the customer sees the penny. Now a different test works. Conditional on heads alone, the original with an independent penny has one joint delay and 03 has none.

Exchange the names 2 and 3 at both ends of 05. Every knock of 05 stays put. Cross the wires again. Now the wager pays four in one direction and loses four in the other. The two crossed rows average to the original in every column. **Two independent private pennies suffice.** [All 120 namings](../reports/two-wrongs/wires.md) · [Four messages and Dido’s own penny](../reports/monty-01/again/README.md#can-we-save-another-symbol)

## The ink and the counts

The height of each point of ink is constant. The two horizontal waves in **What moves the ink?** depend only on height and solve the heat equation. Thus the nonlinear term vanishes and their integrated displacement is a closed-form unforced flow. The ink has no effect on legality or payoffs. The display samples the curves and projects them into pixels. Use **Save print** for the current view, or **How to read the tree** for the two-tree comparison.

[The census](draw_bluff.py) enumerates all legal continuations for three half-moves after each named capture under [FIDE articles 3 and 5](https://handbook.fide.com/chapter/e012023). Each reply stores the number of finishes and the indices of any mating ones in UCI order. It also scores all 120 hands under the [two-plus-three rule](https://www.pokerstars.com/poker/games/omaha/) and feeds the submitted tables to [the studio interpreter](../swirl/monty.py).

Run `python3 -m unittest -v tests.test_bluff` offline from the root to check the stored trees, recount the hands and run the wager. Only rebuilding the embedded data requires the optional chess library. Run `uv run --no-project --with chess==1.11.2 python figures/draw_bluff.py` to do that. The current page can regenerate the print without any installed libraries.
