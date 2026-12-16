# Who sets the slot?

[Reader 24](replies/24.md#pairs) stopped short of signing the distance-two contract. The reader left us an equation. It predicts exactly where to look for a choice the child can inherit.

## A necessity from the reader

Keep the [two-card game](../astra-01/two-apart.md). Alice deals either fair cards or fair opposite pairs with a fair starting slot. Dido sees only the lamps, can take one fresh private fair toss per knock and must reproduce the whole deck law in each deal. In addition, each vector of child cards two places apart must be independent of the entire parent lamp tape. Consider the paired game.

Given Alice’s lamp tape, let $p_i$ be the conditional probability that child cards $i$ and $i+1$ agree. Two consecutive agreements would give three identical cards, impossible under pairs. The endpoints of a triple differ exactly when there is one agreement. They have to differ with probability $1/2$ even given the tape, since they sit in distinct pairs. Thus, almost surely,

$$
p_i+p_{i+1}=1/2, \qquad p_i=p_{i+2}.
$$

The first Astra dealer used a private choice of slot, giving $p_i=1/4$ throughout. Can we reach the extremes, zero and one half?

## A construction after reading the replies

Let the first two parent lamps **pick the child slot**. If they match, test the odd child changes. Otherwise test the even ones. Call this choice $J$. It is fair under both deals. In pairs, one of the two lamps is forced on and the other is fair. In the independent game the lamps themselves are independent fair bits.

Use a fresh private toss for the first colour on knock 4. Write $G_i=1$ when the child changes colour from card $i$ to card $i+1$. For the untested parity of $G$ use the current private toss. For the tested parity use the [all-dark exception](../astra-01/two-apart.md#one-card-between) from the first inventory.

At the $k$th tested change inspect the first $2k+2$ parent lamps. Give a 1 if all odd lamps are lit, all even lamps are lit, or all lamps are dark. At the first failure give a 0, then use fresh private tosses instead of testing. The earliest deadline is knock $2k+3$. We could even start on knock 3.

In pairs, every test passes. Hence every tested edge has conditional agreement probability zero and every untested edge has probability one half. Given the slot, a fair first colour and independent fair boundary changes give independent fair pair orientations. The child’s starting slot is public to anyone who has the first two parent reports.

## Can the same two lamps do both jobs?

We just used the first two lamps to choose the slot and used them again inside every test. In the fair game we have to check the waiting law **given that choice**.

| First two lamps | Passing prefixes of length $2k+2$ |
| --- | ---: |
| 00 | 1, the all-dark word |
| 11 | $2^{k+1}-1$, by inclusion and exclusion |
| 01 | $2^k$, all even lamps lit |
| 10 | $2^k$, all odd lamps lit |

Within each value of $J$, exactly $2^{k+1}$ of the $2^{2k+1}$ prefixes pass. These events are nested, so the probability that the first $k$ tested changes light is $2^{-k}$ even given the slot. The first failure now has exactly the law of the first zero of a fair independent stream. Fresh tosses finish that stream, independently of the first colour and the untested changes. This gives the full fair deck law too.

Condition on the whole parent tape and all tested changes. The initial colour and the untested changes are still independent fair bits. Every gap of at least two cards contains an untested change. Disjoint gaps use disjoint tosses. Thus the first sampled colour and the changes across successive gaps are independent fair bits. Every fixed selection without neighbours is independent of Alice’s lamps, even as a whole infinite sequence by its finite prefixes.

Ask Alice to predict two child cards with a card between them. Even with every lamp, each of the four colour combinations still has probability one quarter. Slide the second card one place closer. In the paired game she knows from her first two lamps alone whether a change is certain or has even odds.

**Finite check.** Starting on knock 3, we tried all 512 nine-lamp words and 128 private settings for the first colour and six changes, ignoring unused tosses. All 33 nonempty selections without neighbours among seven child cards were uniform on each word. Weighting by [Alice’s laws](../../swirl/cards.py#L8-L28) recovered both full seven-card distributions. On all 47 paired-compatible prefixes the conditional agreement probabilities alternated between zero and one half.
