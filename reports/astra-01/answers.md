# The readers’ answer sheets

These are the public replies in session order within each reader. Only the headings and this introduction have been added. The [cards](protocol.md) give the questions. The [report](README.md) separates the planned trials from the follow-ups.

[R1](#r1) · [R2](#r2) · [R3](#r3) · [R4](#r4) · [R5](#r5)

## R1

### R1 opening

I’m confident. Start the penny red and turn it over on each lit knock, including during startup. Show its colour from knock 2 onward. I get `B R B B R`.

For independent cards every lamp string has two equally likely preimages, so the lamps are independent fair bits. For pairs, fix the phase. Within pairs the lamp always lights. Between pairs the lamps are independent fair bits, since choosing the first pair’s order and specifying those lamps determines all subsequent orders. Exactly one of the first two lamps is fair in either phase. Their parity gives a fair starting colour independent of future lamps, even given phase. Following those lamps reproduces the deal.

One knock fails since the first lamp lights with probability 3/4 under pairing. The listener gets comparisons from knock 3 and starts on 4. Each generation costs two knocks.

I’m confident P = NP alone predicts no stellar appearance or penny dynamics. If “other face” means the actual hidden orientation, even unlimited computation leaves two identical reports. Alice could show one reference colour. I’d check whether silence itself carries information.

### R1 after reading

I retain knock 2 and `B R B B R`. The first decisive phrase was “independent of the whole tail beginning at $X_2$.” Dropping the possible partner makes the initial colour a fair switch between two equally distributed tails. This proves the deck law while leaving the child’s flashes predictable.

I wouldn’t sign. I assume one causal rule, a hidden game, and independence from the parent within each game. By knock 5 every five-flash history is possible under independent cards. Given any such history, the child’s first two cards must differ with probability 1/2. On the same history the private tosses have the same law in either game. Averaging over paired histories still gives 1/2, where 3/4 is required. More private tosses cannot help. Naming the game would suffice if the child draws its own phase.

I retain the distinction between computation and physical settling. I revise my proposed colour disclosure. The order asks to change a working preparation. In the first room changing the two complementary pairs for $p,y$ and changing $z$ costs five. In the second $z$ is forced high, so $p$ and its mate, $v,w$ and ten followers cost fourteen. Identical films needn’t imply identical minimum costs.

### R1 transfer

**A. No.** By knock 5 the first two child cards are out. Under independent cards every five-lamp prefix is possible. Independence therefore requires a probability of 1/2 that the two cards differ given each prefix. The same prefix and private toss law give the same odds in the paired deal. Averaging cannot give the required 3/4.

**B. Yes.** Ignore the lamp. For independent cards issue the current toss from knock 4 on. For pairs use toss 1 to pick the starting slot. If entering halfway, issue toss 4 alone. Begin complete pairs on knock 5 in that case and knock 4 otherwise. For each pair issue the current toss followed by its opposite.

**W. Yes.** Issue toss 4, then turn the card over whenever the parent lamp lights. Given the entire lamp sequence each card is the same fair toss or its opposite. Jointly this produces the parent tail from knock 4 with a fresh fair choice between its two colourings. Both games are invariant under exchanging colours and the paired slot remains uniform.

**Six grains.** A fall on move three means equal adjacent final bits. A closed binary cycle has an even number of changes, so six grains give an even number of falls. Allowing one forces zero. Reverse all six final bits, costing six. Allowing two, change just the first mark from 010 to 011. Grains one and two fall. P = NP changes neither minimum.

What if W also requires every pair of cards two knocks apart to be jointly independent of the lamp?

### R1 wait

**Private waiting. I wouldn’t sign.** For any knock $n$, count a success if both first cards have appeared by then and differ. Given any length-$n$ lamp prefix under independent cards, success has probability at most 1/2. Eventual disagreement has conditional probability 1/2 by deck independence, and success implies disagreement.

Every prefix has positive probability under independent cards. Given that prefix, success by $n$ depends only on the first $n$ private tosses, with the same law in either deal. So the bound holds under pairing too. Since Dido starts almost surely, these increasing success events approach eventual disagreement, whose paired probability must be 3/4. This argument allows randomized waiting and imposes no independence on the start time.

**Infinite input. Yes.** Test whether all odd lamps light or all even lamps light. This event is certain under pairing and null under independent cards, since each prescribed parity’s first $m$ lamps all light with probability $2^{-m}$. On a yes, choose a fresh starting slot with toss 1 and deal independent fair pairs from knock 4, allowing an initial singleton. Otherwise issue fresh tosses from knock 4. Within each deal the verdict is almost surely constant.

### R1 pairs

**Adjacent cards. No, confidently.** By knock 5 every parent lamp prefix of length five is possible under independent cards. Given any such prefix the first two child cards must differ with probability 1/2. The same rule and private toss law carry those odds over to pairing, contradicting 3/4. This rules out every dealer.

**Two apart. Yes, confidently.** Write $G_i$ for the change between child cards $i$ and $i+1$. Use toss 1 to select a parity of $G$ uniformly. Start with toss 4 as the first colour. On the unselected parity use fresh independent tosses for changes.

Let $E_m$ mean that among the first $2m$ parent lamps all odd ones light or all even ones light. For the $m$th selected change, starting at $m=1$, test

$$
F_m=E_{m+1}\ \text{or}\ (1^{2m}00\text{ begins the parent tape}).
$$

Issue ones until the first failed test, issue zero there, then use fresh tosses. The test needs knock $2m+2$, before even the earliest deadline $2m+3$.

Pairing passes forever, giving the required random phase and independent fair changes between pairs. Under independent cards the lamps are independent fair bits. The tests nest since $F_{m+1}$ implies $E_{m+1}$. Their probabilities are
$$
2\cdot2^{-m-1}-2^{-2m-2}+2^{-2m-2}=2^{-m}.
$$
Thus the selected changes have exactly the initial run of ones of a fair independent stream, followed after its first zero by independent fair bits. The two streams are independent given the parity.

Given the entire tape and selected parity, every two consecutive changes contain one independent fair unselected bit. Their parity is fair. The independent starting colour masks the first card of each tested vector, giving uniform odds for all four outcomes.

### R1 exit

You could be looking at a star that rings when squeezed or one whose disturbance grows. In the two models Alice can change the interior material constant to match the radius and mass. Every static exterior gravity reading then agrees. Even an instant calculation on those readings would give the same answer for both.

Give Alice a growing mode that doubles every minute. To stay below a visible threshold for three minutes its initial magnitude must be less than one eighth of that threshold. Another minute costs another binary place.

Where does P = NP enter? Give Alice a finite model with short, efficiently checkable histories and a checkable bill for changing the preparation. She can compute a cheapest successful replay in polynomial time, even counting the grains in Dido’s penny. That says nothing about whether she can prepare it in three minutes.

Try the strip with eight marks. Pushes 010 require start 2. Pushes 011 require start 3. Change the final push by hand after starting at 2 and the grain lands at −8.

What measurement could Dido make in those three minutes to distinguish the stars without spoiling the quiet she was asked to observe?

## R2

### R2 opening

I’m confident Dido can start on knock 2. Set the penny red before knock 1 and turn it over whenever the lamp lights. Starting on knock 2, deal the colour showing after each report. I get `B R B B R` on knocks 2 through 6.

For independent cards the lamps are independent fair bits. Either starting colour and a lamp string specify exactly one card string. The same counting argument works for the orientations of successive pairs and the lamps between them. Within pairs the lamp always lights. So for either phase the first two lamps contain one fair bit and one fixed light. Their parity gives a fair starting colour independent of all later lamps. That’s exactly what the original deck has by colour symmetry. The listener can repeat this, spending two more knocks per generation.

I’m confident parameter identification alone can’t certify silence. A model might have one parameter, the knock when a single further `1` occurs. The full record identifies it, yet every choice after knock 2 fits so far. I’d need BIDDER’s rules to check whether any delayed return is possible.

### R2 after reading

I retain knock 2 and `B R B B R`. The first calculation that mattered was the penny telescoping to the difference between the reference card and the current card. By knock 2 the reference has lost its possible partner, so it flips an independent tail by a symmetry of the game. I can now rule out knock 1. The paired lamp’s odds are 3 to 1.

I retain “no certificate at height two.” The decisive calculation was the second difference of `j` versus `(j+1)(j+2)/6`, giving zero versus 1/3. Higher differences vanish. Even knowing the integer leaves two implementations indistinguishable because distributing exponents counts exactly the ordered products. This assumes the work tape stays hidden.

I wouldn’t sign. I assume one causal rule, a hidden game, and independence from Alice’s record within each game. Take any five reports possible under pairs. Fair cards can give those same reports. Conditional on them, Dido uses the same private coin law in both games. Yet independence requires the cards issued on knocks 4 and 5 to match with probability 1/2 under fair cards and 1/4 under pairs. Shared evidence cannot force different conditional laws. Tell Dido the game and I’d sign.

### R2 transfer

**B — Sign.** Ignore the parent. For fair cards deal each fresh toss starting at knock 4. For pairs let toss 1 choose the starting slot. Deal toss 4 as the first visible colour. If it opens a pair, deal its opposite next. If it ends a pair, start fresh next knock. Open every new pair with that knock’s toss and close it with its opposite. All choices come from private coins.

**A — Decline.** My objection stands. Five lit lamps are possible in both games. Given that record the same rule and private coins must give the same chance of matching on knocks 4 and 5. Joint independence requires 1/2 for fair cards and 1/4 for pairs.

**W — Sign.** Deal toss 4, then flip colour on each light beginning at knock 5. Given the entire lamp record each card is the toss or its opposite, hence fair. The original fourth-knock card is also conditionally fair by global colour exchange. The lamps determine the rest from it. This reproduces the whole tail law, with the paired slot still uniform.

**45 or 75.** Both have prime exponents 2 and 1. Distribute the repeated prime in `j(j+1)/2` ways and the other in `j` ways. Dividing by `j` gives `1,3,6,10,…`, hence both rows read `1,−2,1,0,0,…`. Dido can certify silence after height 3. Both pass the 5 test. Have Alice divide by 25 and light the contact on zero remainder. Only 75 lights it.

Could W also require every two consecutive child cards jointly to be independent of the parent record?

### R2 wait

**Private waiting — Decline.** Fix any lamp prefix of length n. Over private tosses, what is the chance that by knock n Dido has issued two cards and the first two differ? Every prefix occurs under fair cards. Conditional on that prefix the eventual first two differ with probability 1/2 by independence. So the chance of having already seen that outcome is at most 1/2.

That bound holds for every prefix, even when Dido uses the tosses to choose her start. Average it under pairs. As n increases these events grow to the event that the first two differ, since Dido starts almost surely. Its probability is therefore at most 1/2. Pairs require 3/4. No independence of the waiting time was used.

**Completed sequence — Sign.** Test whether all odd lamps light or all even lamps light. Pairs guarantee this. Under fair cards the chance of the first m lamps of either specified parity all lighting is 2⁻ᵐ, so the union of the two infinite events has probability zero. Use the result as the deal name in B. Within each deal that choice is constant almost surely, leaving only private tosses to generate the deck from knock 4.

### R2 pairs

**Adjacent cards — Decline, confidently.** The first two alone give the obstruction from A. Conditional on five lit parent lamps, every causal dealer gives the same chance of a match in both games. Independence requires 1/2 in one and 1/4 in the other.

**Two apart — Sign, confidently.** I’ll generate child lamps. Use toss 1 to choose a parity of child lamps uniformly. Use toss 4 for the first card. Thereafter flip the card on each child light. On the unchosen parity use that knock’s fresh toss as the lamp.

For the chosen parity, define E(m) on the first 2m parent lamps. It holds if all odd lamps light, all even lamps light, **or all 2m lamps are dark**. These events decrease with m. Under fair cards their probabilities are

`2 × 2^(-m) − 2^(-2m) + 2^(-2m) = 2^(1−m).`

The dark case exactly replaces the overlap. Under pairs E(m) always holds.

At the jth chosen lamp, light it if E(j+1) holds. At the first failure leave it dark and use independent fresh tosses for every subsequent chosen lamp. The earliest deadline is knock 2j+3, and the test needs only 2j+2 lamps.

Under fair cards the chance of at least j initial chosen lights is 2^(-j). Thus the first dark comes exactly as in fair tosses, followed by fresh tosses. Under pairs the chosen lamps all light. The other parity stays independent and fair, giving the full required law in either game.

Even fixing the parent tape and chosen parity, two successive child lamps include one independent fair toss. Their parity is fair. The private starting colour makes the earlier card fair independently of all child lamps, so each requested vector is uniform.

## R3

### R3 opening

I’m confident Dido can start on knock 2. Set the penny to red before knock 1, flip it whenever the lamp lights, and deal its current colour from knock 2 onward. I get `BRBBR`.

For independent cards, any lamp string has exactly two equally likely card histories, so the lamps are independent fair bits. For pairs, fix the phase. Within pairs the lamp always lights. Between pairs it gives independent fair bits, since either initial pair orientation determines all the rest given those comparisons. The first two knocks therefore include one fair bit independent of later reports. In either game the penny starts dealing with a fair colour independent of future comparisons, just like Alice. The listener gets the original lamp stream from knock 3 onward and can repeat, costing two knocks per generation.

I’m confident no word exposes the machine by limiting frequency. The progression has density 1/4, enough for Copeland–Erdős to give binary normality. A persistent frequency bias would contradict that theorem. I’d check whether the detector gets to count only at known numeral endings, where `10` always occurs.

### R3 after reading

I retain knock 2 and `BRBBR`. “Its possible partner is already out of the picture” was decisive. Conditional on phase, the initial card is an independent fair choice between the tail and its colour exchange. The first flash has probability 3/4 in pairs, so one report cannot supply a fair card deterministically.

I retain “no exposing word” for increasing order. The first calculation that mattered was the complete width. At width five the interiors are `00,01,10,11`. In general even a partial width contributes at most the full sum of absolute interior errors, negligible against the preceding width. Ends 2, 5, 9, 13 all give zero. Reordering can break normality without changing the population.

I wouldn’t sign. Assume one causal rule, game hidden, and independence from Alice’s reports within each game. In the independent game every five-report prefix is possible. Given any such prefix, the first two child cards must differ with probability 1/2. The same prefix and private coin law give exactly the same odds in pairs. Averaging cannot produce the required 3/4. Any fixed start fails, even with unlimited private coins. My objection disappears if Dido is told the game.

### R3 transfer

**A fails.** I retain my refusal. Every five-report prefix has positive probability under independent cards. Conditional on each prefix, the chance of different child cards at knocks 4 and 5 must be 1/2. With the name hidden, the same rule uses the same distribution of private tosses on that prefix in either deal. Averaging in pairs gives 1/2 where 3/4 is required.

**B works.** For independent cards use each toss from knock 4 onward. For pairs let toss 1 select the starting slot. Use toss 4 for the first colour, even if it finishes a partial pair. Thereafter use the current toss at every first slot and give the opposite colour at every second slot. Only private coins enter.

**W works.** Use toss 4 for the first colour, then change colour exactly on flashes from knock 5 onward. Given all parent reports, each card is individually fair. The parent tail from knock 4 has the same conditional law by colour symmetry, since its comparisons leave exactly two complementary possibilities. Dropping four preserves phase.

**No word exposes the doubled printer.** At width m the sum of absolute interior errors at most doubles, and the preceding width’s digit count doubles too. Their ratio still vanishes. A partial spelling costs at most m digits and joins still affect only a bounded number of starts per spelling for each fixed word. Addresses let a listener replay each first copy to predict the entire second copy, covering half the tape in the limit.

Does W survive if every two cards two knocks apart must jointly be independent of all reports?

### R3 wait

**Private waiting still fails.** In pairs the first two child cards must differ with probability 3/4. Since Dido starts almost surely, some finite knock n gives probability greater than 1/2 that she has issued two cards by n and they differ. Some length-n lamp prefix therefore gives conditional probability greater than 1/2 for this event, averaging over private tosses.

That same prefix occurs with positive probability under independent cards. Causality and the unchanged private toss law give the same conditional probability for the event there. Hence the chance the first two cards differ, whenever issued, exceeds 1/2 on that prefix. Independence and the fair independent child law require exactly 1/2. Nobody needs to observe the waiting time.

**The completed sequence works.** Test whether all odd knocks flash or all even knocks flash. Pairs guarantee one of these. Under independent cards, the lamps are independent fair bits, so each parity passes its first k tests with probability 2⁻ᵏ and passes forever with probability zero. Use the resulting almost surely correct deal name in B’s private-coin construction, starting on knock 4. Within each deal the name is almost surely constant.

### R3 pairs

**Adjacent cards fail for every dealer.** The first two must differ with probability 1/2 conditional on each five-lamp prefix in the independent deal. Every prefix occurs there. The same private tosses in law and the same rule force 1/2 in pairs, contradicting 3/4.

**Two apart works.** Build a bit stream S from the lamps that is all ones in pairs and independent fair bits in the independent deal.

Let E₀ contain all tapes. For j ≥ 1 consider prefixes of length 2j+2 extending Eⱼ₋₁. Keep all prefixes with every odd lamp lit or every even lamp lit. They survived all earlier rounds, and their fraction among all length 2j+2 prefixes is at most 2·2⁻⁽ʲ⁺¹⁾ = 2⁻ʲ. Fill with other surviving prefixes in lexical order to exactly fraction 2⁻ʲ of all prefixes, defining Eⱼ. This halves the survivors.

Write ones until the first failed round, then zero at that round, then use the last lamp of each later round. Independent cards give uniform lamp prefixes, so the first zero has the fair waiting law and subsequent bits are fresh and fair. Pairs never fail.

Issue a private fair colour at knock 4. Use another private toss to choose which parity of child comparisons receives successive S bits. For the opposite parity use a fresh private toss per comparison. Bit j is ready by knock 2j+2, before its earliest use at 2j+3. This gives both exact deck laws.

Given all lamps and the chosen parity, each two consecutive comparisons contain one fresh fair bit, so their XOR is fair. The independent starting colour makes either endpoint fair independently of that XOR. Thus every requested two-apart vector is uniform conditionally.

I’m confident in both verdicts.

## R4

### R4 opening

I’m confident two knocks suffice and are necessary. At knock 2 set the penny red if the first two reports differ, black otherwise. Deal that face. From knock 3 on, flip on a light and deal. I get R B R R B. The listener sees 1 1 0 1 and can repeat, losing two knocks each generation.

For independent cards the reports are independent fair bits. For pairs, fix the phase. Every second report is forced on. The intervening reports compare successive independent pair orientations. Those comparisons are independent fair bits because either starting orientation determines a unique continuation for any comparison string. So the first two reports’ parity is fair and independent of all later reports in either phase. One report lights with probability 3/4 for pairs, so cannot supply a fair face.

I’m unsure what the star would look like. P = NP gives me no law for light emission. I’m confident that even an instant solver sees identical reports under global colour exchange. To identify the actual face, let Alice show one reference colour. Replay with all colours exchanged to test this.

### R4 after reading

**Dido Deals.** I retain two knocks. The first decisive observation was that the possible partner of card zero is gone by knock 2. My R B R R B complements the paper’s B R B B R. Both give the same four changes, and either global exchange preserves the law.

**Sponsor.** I decline. I assume one causal rule, a hidden game, and independence from Alice’s whole deck within each game. Five lights occur with positive probability in both games. Given those lights, Dido’s private tosses have the same law in both, so her chance of a change between knocks 4 and 5 must be the same. Independence requires 1/2 and 3/4 respectively. No fixed delay helps.

**Three Minutes Exactly.** I retain my doubt about inferring appearance from P = NP. The doubling rule sharpens “change.” Amending 010 to 011 moves the start from 2 to 3. A late shove from 0 lands at −8.

**Turn a Penny.** I revise my one-bit answer for physical preparation. Identical films hide different costs. Setting x=y=1 lets five grains change. With the moved wire z is always 1, forcing the penny pair, v, w and ten followers to change. Fast physical settling remains an extra assumption.

### R4 transfer

**B — sign.** Use only private tosses. For independent cards deal each knock’s toss from knock 4 onward. For pairs use toss 1 to choose the starting slot fairly. Deal toss 4 first. If that starts a pair, complete it with its opposite. If it ends a pair, begin a fresh pair next knock. Start every fresh pair with that knock’s toss and finish with its opposite. This reproduces the mixture independently of the parent.

**A — decline.** My earlier objection survives even for independence from lamps alone. Condition on five lights. This event has positive probability in both deals. The rule sees the same reports and the same distribution of tosses. Its first two cards therefore have one conditional probability of differing. Joint independence requires 1/2 in one deal and 3/4 in the other.

**W — sign.** Deal toss 4 and turn on every subsequent parent flash. Each card is the fair toss or its opposite given all parent reports. The deck has the law of Alice’s tail from card 4 because global colour exchange makes Alice’s card 4 fair even given every report. The tail keeps the original law. The child's changes still copy the parent's.

**Ring.** In the last column a grain falls exactly where its status (changed or unchanged) differs from its predecessor’s. The number of such boundaries is even. One permitted fall therefore costs six changes. Two permitted falls cost one, by changing grain 1 alone. Leave earlier digits untouched. P = NP changes neither minimum.

Try W with independence required for each adjacent pair of child cards.

### R4 wait

**Private wait — decline.** For each length-n lamp word, ask what fraction of private toss strings produce two different first cards by knock n. Every lamp word is possible with independent cards. In that game, conditional on the word, the first two child cards eventually differ with probability 1/2 by independence. Thus the fraction is at most 1/2 for every word.

The same fractions apply to the paired game because the rule uses only those reports and tosses by knock n. Averaging gives at most 1/2 for each n. These events increase to the event that the first two cards differ, since Dido starts almost surely. The paired game requires 3/4. This argument allows the wait to depend on the tosses and never requires the wait itself to be independent.

**Completed sequence — sign.** Test whether every odd knock lights or every even knock lights. Pairs guarantee this event. With independent cards, each parity’s first m lamps all light with probability 2⁻ᵐ, so the event has probability zero. Use the inferred game and my private-toss construction from B starting at knock 4. Within each game the inference is almost surely constant, preserving independence.

### R4 pairs

**Adjacent — decline, confidently.** Given five lights, the same private toss distribution drives either game. Independence of the first two cards from the lamp tape would require their conditional probability of differing to be both 1/2 and 3/4. This rules out every dealer.

**Distance two — sign, confidently.** Use toss 1 to choose one parity of child comparisons uniformly. Deal toss 4 first. Thereafter turn the card on a 1 in the following comparison stream.

On the unchosen parity use the current private toss. At the kth comparison of the chosen parity, examine the first 2(k+1) parent reports, already available. Pass if all odd reports light, all even reports light, or every report is dark. Emit 1 while passing, 0 at the first failure, then use fresh current tosses forever on this parity too.

Pairs always pass. Thus one parity lights throughout and the other is independently fair, exactly the paired comparison law with uniform slot.

With independent cards, reports are independent fair bits. The tests are nested. Of the 4^(k+1) prefixes, the two all-lit parity conditions each admit 2^(k+1), overlap on one, and the all-dark exception adds one back. Hence the probability of passing through k is 2^(-k). The first failure therefore has the law of the first zero of independent fair bits. Fresh tosses complete that law, independently of the other parity. The fair starting card gives the full deck law in both games.

Given the parent tape and chosen parity, each two-step change is the XOR of one fresh fair toss and an independent comparison. The earlier card is uniform even given all comparisons, thanks to toss 4. Thus each requested vector is conditionally uniform.

### R4 exit

I’d ask what your telescope measures. Give it the radius and every reading of the static exterior gravitational field. The two model stars in *Three Minutes Exactly* still look alike. Alice can vary the material constant to match their radii at equal compactness. A small squeeze reveals a difference. One rings, the other has a growing radial mode.

P = NP gives Alice a way to plan. If a candidate history has polynomial length and she can efficiently check the dynamics, observations and bill, she can find a cheapest compatible history in polynomial time. Include the telescope and the penny in that history if they meet the same conditions. The equality supplies no law making matter settle into that history or guaranteeing an answer within three minutes.

Try six grains in a ring with alternating words 010 and 101. Reverse the first grain’s last reading. Each boundary between changed and unchanged last digits causes a fall. Boundaries come in pairs. Allow one fall and all six starts must change. Allow two and one change suffices.

My question is how much time Alice would need to measure and set the initial disturbance to one more binary place before the next doubling.

## R5

### R5 opening

I’m confident Dido can start on knock 2. Set heads for red before knock 1. Flip on every lit lamp, including during startup. Deal the face showing from knock 2 onward. I get B R B B R.

The penny tracks Alice up to a colour swap. Its first dealt face records whether cards 0 and 2 differ. For fair cards that’s a fair bit independent of all later lamps. For pairs, fix either starting position. Each within-pair lamp is lit. Each boundary gives a fresh fair bit because the next pair’s order is independently fair. Exactly one of the first two lamps is a boundary. So the penny supplies a fair starting colour independent of future comparisons, just as Alice does. Each generation costs two knocks. Check knock 1 alone under pairs. The lamp lights with probability 3/4, so no deterministic choice gives fair colour.

I’m confident an inclusive stopping test fails. Wire “will stop” to loop and “won’t” to stop. Test itself. A sound printer certifying “machine n never prints n” must omit its own integer address, making that omitted certificate true.

### R5 after reading

I’d decline. I assume one causal rule, a hidden game, and a child independent of Alice’s whole record within each game. In the fair game, given any five parent flashes, the first two child cards must match with probability 1/2. Every five-flash pattern has positive probability there. On the same pattern Dido has exactly the same private toss law in either game. Averaging over paired patterns therefore still gives 1/2. Pairs require 1/4. Any fixed delay fails. Tell Dido the game and I’d sign. She can toss for the offset before starting.

I retain knock 2 and B R B B R. “Its possible partner is already out of the picture” explains why the reference can independently swap the whole tail. The copied flashes expose dependence.

I retain the reversed stopping switch and revise the certificate example to cover halting directly. “Stop as soon as A prints i” forces a sound publisher to omit the watcher’s own address. An inspector restricted to older machines escapes that switch.

“Held position” mattered. At total 28 two strikes force 14 twice, fixing the partition under relabeling. At 29, (15,14) passes both pegs but fails first-payment equality. Can Dido change the total?

### R5 transfer

**A. Decline.** I keep my verdict. Every five-lamp history occurs in the fair game. Conditional on any such history, independence forces probability 1/2 that the cards issued on knocks 4 and 5 match. The same history gives the same rule and private toss distribution in the paired game. Averaging still gives 1/2. Pairs require 1/4.

**B. Sign.** Ignore the lamps. For fair cards use each toss from knock 4 onward. For pairs use toss 1 to choose the starting slot uniformly. At knock 4 use a fresh toss for the first visible colour. If this is the second slot, begin a new pair next knock. For every new pair toss for its first colour and issue the opposite next. This samples exactly the independent pair orders and random slot.

**W. Sign.** I’d change my verdict for single cards. Toss for the colour at knock 4, then flip colour on each subsequent flash. Given even the whole lamp record, each colour is the initial fair bit up to a fixed swap. The deck follows Alice’s tail from card 4 up to a fair global swap, preserving both laws.

**Slip.** The faces require identical answers exactly when no allowed deadline reaches a halt. Simulate 100 steps for the capped test. With all finite requests, a universal clerk would decide self-halting by reversing “safe.” Only the uniform verdict across unbounded deadlines needs a halting service for the original programs. It cannot recover a lost face.

**Test.** In W require independence for each adjacent pair jointly. Does the first pair already break the contract?

### R5 wait

**Private waiting.** I’d decline. Count a success by knock n if Dido has issued at least two cards and the first two differ. In the fair game, given any n-lamp prefix, the eventual probability of a difference is 1/2 by independence. Every prefix is possible. So the conditional probability of success by n is at most 1/2 on every prefix.

That bound transfers to the paired game. Success by n depends only on the prefix and the first n private tosses, whose distribution is unchanged even when Dido uses them to choose her start. Average over the paired prefixes. As n increases, successes accumulate to the event that the first two cards differ, since Dido starts almost surely. Its probability is at most 1/2. The required probability is 3/4. This argument never assumes independent waiting times.

**Completed record.** I’d sign. Test whether all odd lamps are lit or all even lamps are lit. Pairs guarantee this. For fair cards, the first k lamps of either fixed parity compare disjoint independent card pairs, so all k light with probability 2⁻ᵏ. The test identifies the game almost surely. Run B’s private sampler from knock 4, reserving toss 1 for the paired offset.

### R5 pairs

**Adjacent.** Confident no. Every five-lamp prefix occurs under fair cards, so the first two child cards must differ with conditional probability 1/2 on every prefix. The same rule and toss law carry that probability into pairs, which require 3/4. This rules out every dealer.

**Two apart.** Confident yes. Use toss 1 to choose one parity of child lamps uniformly. Supply that parity with fresh independent tosses. Use toss 2 for the first child colour on knock 4. Thereafter flip colour exactly on lit child lamps.

For lamp number k within the other parity, inspect the first 2k+2 parent lamps. These are available by knock 2k+3, the earliest this lamp could be due. Light it if all odd lamps in that prefix are lit, all even lamps are lit, or the entire prefix is dark. At the first failed test emit dark. From then on use fresh private tosses instead of testing.

In pairs all tests pass. Thus a uniform parity is always lit and the boundary lamps are independent fair bits, exactly the paired law.

For fair cards every parent lamp string of given length is equiprobable (two card histories each). The passing sets are nested. Of the length 2k+2 strings, exactly 2·2^(k+1) pass, since the all-dark exception compensates for counting all-lit twice. Survival through k has probability 2^(-k). Thus the first dark has the fair waiting law, followed by independent fair bits. Both child lamp streams are independent and fair given the parity choice.

Even fixing the parent tape and parity, any two consecutive child lamps include a fresh fair bit independent of the other. Their XOR is fair. The independent starting colour makes the earlier card uniform even given all child lamps. Hence each distance-two vector is uniform conditional on the tape.
