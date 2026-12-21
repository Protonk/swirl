# Field cards for the first Astra inventory

The game and manuscripts were fixed at [Swirl 216356b](https://github.com/Protonk/swirl/tree/216356bbbb2e0a37dd97588b00a4a6c5619b0379). The [report](README.md) and [answers](answers.md) contain spoilers. A facilitator can deal the cards below one at a time.

## How we ran it

Five fresh Astra contexts received no parent conversation. Each kept its own history through the session. Each was told to use only the assigned material, work alone, save a short public answer before the next card and stop. These were instructions in a shared workspace. No correctness feedback or other readers’ answers were given between cards. R4 received a logistical reminder about saving the first reply.

We fixed the first three cards, routes and scoring criteria before the first answer. We deliberately repeated the star route. The order of A and B alternated, with W always last. All readers saw the deal first. A and B are separate offers.

| Reader | Opening topic | Extra reading after [Dido Deals](../../papers/dido-deals/dido-deals.md) | Order |
| --- | --- | --- | --- |
| R1 | Star | [Three Minutes Exactly](../../papers/three-minutes-exactly/three-minutes-exactly.md) and [Turn a Penny for Five Cents](../../papers/turn-a-penny-for-five-cents/turn-a-penny-for-five-cents.md) | ABW |
| R2 | Identification | [The Two Children of 342](../../papers/the-two-children-of-342/the-two-children-of-342.md) | BAW |
| R3 | Printer | [The Address of a Zero](../../papers/the-address-of-a-zero/the-address-of-a-zero.md) | ABW |
| R4 | Star | Same as R1 | BAW |
| R5 | Machines | [Gödel and Turing at the Same Bench](../../papers/godel-and-turing-at-the-same-bench/godel-and-turing-at-the-same-bench.md) and [Whose Turn Is It?](../../papers/whose-turn-is-it/whose-turn-is-it.md) | ABW |

## 1. Opening

Use this common opening and append only the assigned question. Allow 190 words. The excerpts come from the start of the [original README](https://github.com/Protonk/swirl/blob/900f1c55e66ee5471efabf4513851a2dadd4e712/README.md) and [Take the next deal](../../welcome/README.md). Links to answers were removed.

> Read the two excerpts in order. The six knocks illustrate a run. Probabilities are over fresh plays. Work from this card alone before seeing any worked answer.
>
> Give your prediction for Dido, including a start knock and the first outputs if possible. Say why it ought to work or give an obstruction. Answer the assigned counterfactual as far as you can. Give one check that could change your mind or a rule you would need specified. Mark your confidence in each answer in your own words.
>
> > Which quantities can two inhabitants of a disordered system measure with an uncertainty that depends only on where they began and where they stopped?
>
> # Swirl
>
> Alice lays three cards under a cover, in order red, red, black. She uses the first card as a reference and turns on a lamp whenever the next card differs from the previous one. Dido, who sees only the lamp, writes `01`. She knows the last two cards have different colours. Exactly one is red. Exchange every red for black and she sees the same thing. She can settle a counting question without being able to name either card.
>
> Alice and Dido live inside the experiment. A clock can tell them when to look. A lamp can give them a relation between things they cannot see. Their evidence is the sequence of replies they can take home. The investigator keeps the hidden cards to score the answer.
>
> **Can Dido deal the cards for somebody else?** She has never seen a card. Give her a penny and let her try.
>
> # Take the next deal
>
> Alice covers the cards. At every knock she slides one card past its predecessor. The lamp lights if the colours differ. You are Dido. You get
>
> ~~~text
> knock    1 2 3 4 5 6
> lamp     0 1 1 1 0 1
> ~~~
>
> Behind the cover Alice either tosses a fair coin for each card or deals independent fair pairs `RB` and `BR`. In the second game you might have joined at either place in a pair, with equal chances. She keeps her choice of game to herself.
>
> **Can you take Alice's place for the next player?** You have a penny, a supply of cards with red on one side and black on the other, and a second lamp wired like the first. You can set the penny and turn it over. No tossing. Count off a fixed number of reports to get started. Issue your first card on the last of those knocks and one card on every knock thereafter. The next player gets the comparisons on the new deck and the corresponding knocks.
>
> Use one rule that works for either deal. For every length your new deck must have the right probabilities for whole strings of cards. Can your listener do it again? How many knocks does each generation cost?

**R1 and R4**

> 1. **What would a star look like in a universe where P = NP everywhere?** Keep it quiet for three minutes. Make the penny in Dido's hand out of the same stuff. What is the least Alice has to change to give Dido the other face?

**R2**

> 2. **Suppose every parameter could be identified. Would every experiment have a unique explanation?** BIDDER's watcher hears `1, −1`. The evaluator has put down the pencil. Can she certify that all later reports will be zero?

**R3**

> 3. **Suppose a machine could always be detected by counting words in its output.** Give Dido the binary spellings of `2, 6, 10, 14, …` run together. Which word will expose the machine? What would have to go wrong with Copeland–Erdős?

**R5**

> 4. **Suppose every machine could find out whether any machine would stop. Could we still build the machines we build here?** Let the answer operate a switch. Then try making a machine that issues only correct certificates, using integers for everything, including its own address.

## 2. After reading

Append the Markdown paths from the table, beginning with Dido Deals. Allow 210 words. Leave the sponsor’s offer as written.

> Read Dido Deals and the assigned Markdown listed below. Try the example. Give the shortest result that would survive a change of labels. Report one specific claim you revise or retain in each answer, the evidence and any remaining objection. Identify the first phrase or calculation that mattered. It is fine to disagree or have no snag.
>
> A sponsor offers Dido one private independent fair toss per knock starting at knock 1. “That pays for an independent child. Start issuing on knock 4.” Would you sign? State what you have assumed.

## 3. Transfer

Use the three clauses in the assigned order. Append the matching problem and the common closing line. Allow 270 words.

> The sponsor allows as much working memory as needed and one independent private fair toss at each knock starting at knock 1. She must start on knock 4, then issue one card per knock. In each deal separately the entire child deck must have the original law, averaging over the starting slot in the paired deal. Judge each contract separately. Give a construction or a concrete obstruction. No hints from other papers.
>
> A. The name of the deal stays hidden. The whole child deck jointly must be independent of the entire parent lamp sequence.
>
> B. The name alone is disclosed before setup. The whole child deck jointly must be independent of the entire parent lamp sequence.
>
> W. The name is hidden. Keep the full child law. Each individual child card must be independent of the entire parent lamp sequence, considered one card at a time.

**R1 and R4**

> Use the three-knock grain rule. Six grains form a closed ring, both contacts on the preceding grain. Working starting words alternate 010 and 101, beginning with 010. Change the first grain’s reading just before move three to its opposite. All must survive the first two moves. At most one may fall on the third. What is the least number of starting marks changed? Try allowing two falls instead. What, if anything, would P = NP do here?

**R2**

> The candidate integers are now 45 and 75. Compare the complete height rows, including their first few values. Alice offers a contact testing divisibility by 5. What can Dido decide? Name one observation that would settle any remaining ambiguity and say how she gets it.

**R3**

> Starting at 2 and advancing by 4, print each binary spelling twice in succession before going on to the next integer. Does any fixed word betray this printer by its limiting overlapping frequency, even for stops partway through a pair? What could a listener with the addresses predict?

**R5**

> A slip keeps program e and loses a bit b. Both faces were possible. A reader can request any n and is owed b if e(e) halted by step n and 0 otherwise. No replacement for b was kept. Can a clerk always decide from e whether omission was safe for every permitted request? Compare requests capped at 100 with all finite requests. Give the exact place you need any extra permission.

**Everyone**

> End with a change to a rule or measurement that another player could test.

## Follow-ups

These questions were added during the run. They measure what readers could do with the preceding cards in view. The waiting question came before the pairs question.

### 4. Wait

All five, 200 words.

> Try one change to A. The deal stays hidden. The whole child deck must still be independent of the entire parent lamp sequence within each deal and have the original law. Keep the private tosses and memory. Dido may choose when to start, using only knocks, lamps and tosses so far. No deadline. She must start with probability one in each deal and then issue one card per knock. The waiting time stays private and is excluded from the independence test. Would you sign? Give a construction or a proof that covers randomized waiting.
>
> Now grant her the entire infinite lamp sequence as a mathematical input before knock 1, allowing a rule to use even a property of the completed sequence. Keep the deal hidden and the private tosses. Could she start on knock 4 under that permission? Say exactly which observation or event your answer uses.

### 5. Pairs

All five, 320 words. We combined the two proposals from the end of card 3. We asked readers to spend at most a few minutes on a first attempt and told them a snag was as useful as a solution.

> Keep W, the hidden deal, the knock 4 start and the same private toss budget. Require the child deck to have its full original law within each deal. Consider two separate additions.
>
> 1. For every i, the vector of child cards (i, i+1) must be independent of the entire parent lamp tape.
> 2. For every i, the vector of child cards (i, i+2) must be independent of the entire parent lamp tape.
>
> Test each vector separately. The rule can be different in the two trials. Would you sign either? Give your best construction or obstruction and your confidence. A partial result is welcome. Distinguish what breaks in a particular construction from anything ruled out for every dealer.

### Exit

R1 and R4 only, 200 words. No further reading.

> Come back to your first question. Another player has asked, “What would a star look like in a universe where P = NP everywhere?” Give them the strongest answer you would now stand behind. Leave them one concrete consequence they can check and say what question you still have.

## Investigator’s notes

Seven other Astra agents had support jobs. Before play, three checked the design, worked the card contracts independently and checked the topic problems. After play, separate reviewers compared openings with revisions, scored the transfer and wait replies without the first two rounds or our key, challenged the pair constructions, and checked the report against the evidence. Only R1–R5 count as readers.

### What counted

These were the criteria set for the first three cards, summarized here for reuse.

1. Record the first legal starting knock offered, the argument for whole words, iteration, any lower bound actually given and the first objection on the assigned topic. Accept complementary colours. Matching lamps alone leaves the first colour untested. Keep requests for missing rules separate from errors.
2. Mark a claim retained, revised, qualified or unclear. Require either an explicit revision or incompatible answers under the same conditions to infer a change of mind. Record the evidence the reader cites. For the sponsor, record who is independent of what and who knows the deal. The offer deliberately leaves room for interpretation.
3. For each contract separately, mark the argument supported, incomplete or contradicted. Require a common prefix with incompatible odds or an equivalent obstruction for A. For B require a legal private schedule including a fresh starting slot. For W require a full deck law plus the conditional law of each card. Accept other valid constructions. Check each new topic problem separately. Count resistance as useful when the reader can show a failure and make a nearby game work.

The [report](README.md) gives the outcomes. The independent scorer and the facilitator both found support on all three contracts and each reader’s assigned transfer problem. R3’s short argument uses the full-width estimate in [The Address of a Zero](../../papers/the-address-of-a-zero/the-address-of-a-zero.md#suppose-copelanderdős-failed-on-this-very-tape).

The two ring solutions treat the requested reading as a constraint on a new preparation. We enumerated all $8^6$ starting tuples, kept odd first marks and used [first_loss](https://github.com/Protonk/swirl/blob/900f1c55e66ee5471efabf4513851a2dadd4e712/swirl/grains.py#L14-L46) to require survival through move two. At most one fall on move three leaves four preparations. At most two falls leave 64. Their minimum numbers of changed marks relative to (2,5,2,5,2,5) are six and one.

### What this run can tell us

These are five sessions from one model family, with one deliberate repeat and no untreated group. The route assignments and reading order were chosen. The prompt asked for a revision or retention and a new test. The next answers show what readers could do under those invitations. They cannot establish which sentence taught it, whether an unprompted reader would go that far, or how other models would respond.

The packet also settled two things for the readers. The six lamps illustrate one run, and probabilities refer to fresh plays. We did not test how often someone would condition on those six lamps unaided, or how easily someone would find the manuscripts without a guide. All five had just found the infinite parity test in the waiting game when they took up the two-card problem. Give a future group the two-card problem first to test how much that order mattered.
