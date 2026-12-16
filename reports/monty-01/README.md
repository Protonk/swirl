# What did Monty leave on the clock?

*14 December 2026 · twelve Sol readers, six Sol builders and four Astra coordinators*

[Play first](../../onboarding/README.md#what-time-is-the-goat) · [The paper](../../papers/what-time-is-the-goat/what-time-is-the-goat.md) · [Protocol](protocol.md) · [Cards](cards.md)

We gave away two thirds. All twelve readers could defend it, tell us when it failed as a conditional probability, make a paying decision and supply a replacement clock. Naming Monty Hall early or late produced no separation on those questions. The spelling of the famous answer gave us very little to measure.

**The builders gave us two clocks that fail together in opposite ways.** Choose between them with one fresh private penny and the two failures cancel exactly. Let the customer see the penny and they return. The [six machines and their checks](again/README.md) are the part of this flight I would give the next builder.

## The first question

Alice refuses to pay for a replacement clock. Dido has preserved the distribution of waiting times, how often each door opens and the chance of winning by always switching. Each reader gets one question before ruling. Six see the title of the puzzle up front. The other six get it after their ruling. We balanced the order of the three later studio descriptions within each group.

| Studio order | Title up front | Title later |
| --- | --- | --- |
| 123 | [06](replies/06.md#question) | [07](replies/07.md#question) |
| 132 | [02](replies/02.md#question) | [01](replies/01.md#question) |
| 213 | [09](replies/09.md#question) | [14](replies/14.md#question) |
| 231 | [17](replies/17.md#question) | [04](replies/04.md#question) |
| 312 | [15](replies/15.md#question) | [12](replies/12.md#question) |
| 321 | [11](replies/11.md#question) | [18](replies/18.md#question) |

All twelve asked about timing and success. Most asked for the chance of winning **given** the door and wait. [15](replies/15.md#question) went the other way.

> For each door the host opens, how does the waiting time depend on whether the contestant initially picked the prize, before and after the replacement?

That question has real force once the prize and intended door are fixed across replacements. Knowing the wait distribution for each prize case at each door then specifies how to split every old count. Asking the reverse question can leave open how often each door and wait occurs together. [02](replies/02.md#ruling) and [17](replies/17.md#ruling) added that second check in their rulings.

No reader spent the opening question asking which promise Alice had bought. All six builders asked about acceptance. We had given the builders the apparatus first and expressly asked for a question for the customer. This comparison suggests a change to the invitation. It cannot separate the influence of a job title from the additional information.

## When is two thirds safe?

The contestant holds A. An equally likely prize at A, B or C stands behind a door. Monty always shows a goat at one of B and C, then always offers the other closed door. Switching wins precisely when A loses. On the subset where C opens, a compulsory opening for a prize at B competes with a discretionary opening for a prize at A. [18](replies/18.md#contract) gives the two directions of the complement. [02](replies/02.md#contract) makes C compulsory on ties too, cutting the conditional figure to a half.

The signed order uses a fair private probe of B or C, taking the other if the probe hits the prize. A separate ticket is uniform on 0, 1, 2. All draws are independent. The clocks change only when the intended door opens. Each opens on knock one unless it waits for knock two.

| Wait when… | Switch wins given early C | Given late C | Switch early, stay late |
| --- | ---: | ---: | ---: |
| One finds the prize on the probe | 1/2 | 1 | 1/3 |
| Two draws zero | 2/3 | 2/3 | 5/9 |
| Three finds the prize at A | 1 | 0 | 1 |

[01](replies/01.md#studios) lists the three equally likely prize and probe pairs opening C. Each row of this table comes from crossing those pairs with the three tickets. Each clock opens C early on six of the eighteen draws and late on three. B has the same counts. [09](replies/09.md#studios) extends the check to entire ordered runs. Every clock passes an audit ending at the offer.

After early C, switching for free is defensible in all three studios. [04](replies/04.md#penny) prices a switch at a penny for a dollar prize. Now its chance must exceed 0.505 to make paying preferable. Everyone kept the penny in One and spent it in Two and Three. Everyone also found the six messages needed to reproduce the knock on the actual sealed draw. This is much more than reciting a strategy.

The [independent review](review/play.csv) credited every reader on each of the eleven checks. I retained two wording cautions. In [01](replies/01.md#contract) the one third is a joint mass, as the final ratio shows. In [11](replies/11.md#ticket) the phrase “A always opens early” must mean plays where A holds the prize. Door A stays shut. On the builder side [10](replies/10.md#test) gave a bad witness despite a correct diagnosis. AC0 opens C, while CB0 opens B. Compare AB0 with CB0 to hold B fixed. The submitted machines themselves passed.

## Two return visits

The independent answers were already in before either visit. We used the original sessions, gave no results and kept the new cards outside the first review.

**[The accountant answers](quotes/README.md).** We granted every reader the same conditional odds at each door and time. Every strategy using only one of those observations still earned the old score. All twelve readers built a counterexample for a strategy using both. All twelve made the discrepancy matter to an optimal player with a fee schedule. [13](replies/13.md#bench) had asked at the bench whether preserving the optimal decision and score would suffice.

**[Dido loses her die](again/README.md).** [03](replies/03.md#test) had independently proposed ordering two studios on one play. First each builder had to replace the clock without fresh randomness. All six built an optimal machine for a single order and all six diagnosed the loss when two orders were combined. Four machines never made One and Two wait together off A. Two made them wait together twice as often as they should. A common private toss between opposite machines repairs even the law of all three answers together. That last experiment was ours.

## What I would issue next

Keep the first question. Hold back the comparison table and the phrase “waiting times” for one opening. Give the reader a stack of played tickets with the corners torn off. The payoff and door are printed on the body. The knock is on the corner. The clerk has preserved every corner in a separate drawer.

> Which tickets may I put back together in any order? Which customer would make you change your answer?

Ask for a permitted operation before naming any statistic. We already know that these readers can calculate the odds once we tell them what gets observed. We have little evidence yet about which records they would elect to keep in the first place.

## Record and replay

The first [issue](https://github.com/Protonk/swirl/blob/043b030aa3bdf9a5abcbc06bb86f781e6aa4d05d/reports/monty-01/protocol.md) fixed the questions and review before launch. We have 132 first answers, [12 additional builder answers](return.md) and [24 additional reader answers](quotes.md). The follow-ups are exploratory. Two Astra coordinators checked the design. Two others took the [openings](review/opening.csv) and [play](review/play.csv) separately with assignments omitted. The opening reviewer saw the rulings with the questions, and only then the builder questions. The facilitator knew the assignments, ran the tables and checked the returns.

Each seat was a fresh `gpt-6.2-sol` conversation. Isolation relied on instructions in a shared workspace. Before answering, 09 asked who issued the temporary script. I identified the authorized Swirl reading and the repository's copy of the desk, without supplying a rule or answer. The apparent agreement of these sessions cannot establish how the model acquired its answer. The later-title invitation already contained doors, switching and two thirds.

The [roster](roster.csv) records the seed's assignment and prompt hashes. [Plan](plan.json), [builder return](again/plan.json) and [reader return](quotes/plan.json) name the three source revisions. The final desk can recreate all three. Follow the [invitation](protocol.md#repeat) for the first round. Keep the same seed and use `prepare "$work/again" --visit return` and `prepare "$work/quotes" --visit quotes` with the same dealer. Resume each seat in the roster of its visit. Archive to `"$work/record/again"` and `"$work/record/quotes"` respectively. The bench accepts that parent record folder as an argument.

~~~sh
python3 -m swirl.monty
python3 reports/monty-01/deal.py check reports/monty-01
python3 reports/monty-01/deal.py check reports/monty-01/again
python3 reports/monty-01/deal.py check reports/monty-01/quotes
python3 reports/monty-01/bench.py
python3 -m unittest -v tests.test_monty
~~~
