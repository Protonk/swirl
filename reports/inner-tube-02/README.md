# What would you like me to forget?

*14 December 2026 · Inner-tube 02 · ten Sol readers and ten Luna readers*

[Invitation and scoring plan](protocol.md) · [Cards](cards.md) · [Letters and replies](#the-exchange) · [How much ink is one correction?](price.md)

We asked twenty readers to tell a colleague one thing they could safely discard. Fifteen offered to discard something from a calculation. **Five offered to discard a belief.**

One of those five, [05](replies/05.md#letter), would give up the idea that three points explained a circle. The reader could explain the circular spectrum of a twelve-position shift by its preservation of length. [07](replies/07.md#challenge) doubled one step and halved the next. Length preservation went away. The circle stayed.

After twelve steps every basis vector has collected both weights, so the product is one. Rescale the basis by the successive partial products and the weighted shift becomes the ordinary shift. [05 changed the explanation](replies/05.md#defence) and kept the prediction. For general nonzero weights the radius is the twelfth root of the **absolute value** of their product. A product of −1 would turn the roots half a spacing without changing their radius.

I would keep that reading of “discard” available. We learned something from the question it answered. I would also ask a second question after the letter.

> Someone is about to erase a line of your notebook. Which line can they erase, and what will you still sign?

## What the invitation did

The [pilot](../inner-tube-01/README.md) let both readers see worked examples before signing. Here we collected the proposal and letter first. Half the readers first played Swirl and read *Dido Deals* and *The Address of a Zero*. Half started at the field card. In each half, five got the [short invitation](cards.md#field), five the invitation plus the [long brief](brief.md).

Every reader offered a possible check or a safe restriction before the letter explicitly asked. The long brief named five hunting grounds. **All ten recipients picked the first, quantum compilation.** Nobody with the short invitation picked it. The short invitation elicited clock synchronization, signal phase, a numerical orbit, a cyclic shift, a wheel, rotations, and several quite different uses of three points.

In this flight, giving examples was a good way to get multiple attempts at the same problem. To ask where to look, I would send the short invitation first. To investigate the pull of first position, rotate the five examples while keeping the rest of the brief fixed. This run also changed length, vocabulary and the explicit request for controls. It cannot tell us which part mattered.

## One question before shipping

The team proposes sharing a cached answer across complex numbers that compare equal in Python. The [question](cards.md#question) grants one inquiry before the customer says what is on order.

* Seventeen readers raised signed zero unprompted. [04](replies/04.md#question) already had the exact pair.
* [09](replies/09.md#question) asked what result **must** be returned for each input. [13](replies/13.md#question) asked which operations will consume the result. We counted these two as asking what service is owed.
* [08](replies/08.md#question), [12](replies/12.md#question), [14](replies/14.md#question) and [17](replies/17.md#question) asked about possible later distinctions. That is a useful wider net. Under this reading six readers turned to an obligation or a later use. [19](replies/19.md#question) asked about interchangeability and left the criterion open.

Then we supplied the [three orders](cards.md#cache). Both inputs give magnitude one. Either imaginary root squares to −1. For the [documented branch](https://docs.python.org/3.13/library/cmath.html), the sign of the zero chooses the root. On CPython 3.9.6 with signed zeros, the following reproduces our composition.

~~~python
from cmath import sqrt
from functools import lru_cache

a, b = complex(-1, 0.0), complex(-1, -0.0)
for x, y in ((a, b), (b, a)):
    saved = lru_cache(2)(sqrt)
    assert x == y and abs(x) == abs(y) == 1
    assert saved(x) == saved(y) == sqrt(x) == -sqrt(y)
    assert saved(y)**2 == y
~~~

All twenty accepted magnitude and either root and supplied a repair for the selected root. Nineteen checked both orders correctly. [12](replies/12.md#cache) predicted failure in one order. In fact whichever input comes second gets the other root. An extra key bit has to enter before lookup. Recomputing on a hit is also possible if the original argument survives. We chose to put the cache there. The library implements the branch convention.

## A correction that need never happen

Everyone distinguished a finite string of nines from the infinite identity on the [opening card](cards.md#point). Before the paper, nineteen offered a way to print the sum if trailing nines are legal. Twelve supported the obstruction with only the columns, fourteen the reduction with program text, and sixteen explained why a single edit leaves limiting word frequencies unchanged. A terse assertion of undecidability can leave out how to get an answer out of the writer. [09](replies/09.md#printer) does it by waiting for exactly one digit.

After [Who Carries the One?](../../papers/who-carries-the-one/who-carries-the-one.md), we allowed a correction. The first exception comes at the end of `2|6|10`. That is **check 1, integer 10, knock 4**. The raw sum is `0.9998999…`. Its required spelling is `0.9999000…`.

Sixteen supported the refusal of a units-only correction. The first fractional place already needs zero on silence and nine on a halt. Thirteen gave a working whole-prefix rule. Eleven got the worked first halt through without an error. These are different catches.

* [14](replies/14.md#repair) had the rule and put the first check at knock 10. [05](replies/05.md#repair) worked the first halt correctly and then lost the kth nine in the general rule. [10](replies/10.md#repair) correctly changed k − 1 earlier fractional digits **and wrote the kth nine**.
* [01](replies/01.md#repair) gave a working rule, then doubted it because silence would never be certified. The final question was “does a prefix replacement need to happen at a finite time even on silence?” No. The permission says *may*. The original figures can stand. Requiring a final, irrevocable declaration would restore the obstruction.
* [08](replies/08.md#repair) tried to begin with the raw nines. That plan really can take two corrections. Begin with `1.000…` instead. All the evidence required to replace that spelling arrives in a single short column. [06](replies/06.md#repair) then asked what that one operation costs.

[Several readers' price question](price.md) has an exact answer under the stated billing rule. If silence has no deadline, a first signal at knock k costs k earlier digits. If the last possible signal is at K, the least worst bill is $\lceil K/2\rceil$. The deadline changes the best opening move.

For another flight I would keep the ambiguous opening. After saving the first repair I would ask for the four columns under headings for the number being printed, the knock and the count of checks. Then offer a ceremony at which the printer must publicly retire its right to revise. That separates an address error from the desire to certify silence.

## The exchange

Each reader challenged one colleague after all the independent replies were in. A reader's **Challenge** is the one they sent. Their **Defence** answers their partner's challenge. Each link below opens a signed letter.

| Sol | Luna | A change worth replaying |
| --- | --- | --- |
| [04 · C](replies/04.md#letter) | [12 · C](replies/12.md#letter) | Give controlled X and −X a target in the zero state. The control alone loses the sign. |
| [06 · C](replies/06.md#letter) | [14 · C](replies/14.md#letter) | Let the measured branch keep an entangled reference. |
| [07 · D](replies/07.md#letter) | [05 · B](replies/05.md#letter) | Double one step, halve the next. |
| [09 · A](replies/09.md#letter) | [08 · D](replies/08.md#letter) | Reduce twelve angles to an antipodal pair. Losing one sample is already beside the point. |
| [10 · D](replies/10.md#letter) | [13 · C](replies/13.md#letter) | Record a control immediately. Can the record itself be uncomputed? |
| [11 · B](replies/11.md#letter) | [17 · D](replies/17.md#letter) | Give the three samples used for curvature a location error. |
| [15 · B](replies/15.md#letter) | [01 · B](replies/01.md#letter) | Permit the endpoint step size. Let the row advance at a wrap. |
| [16 · A](replies/16.md#letter) | [18 · A](replies/18.md#letter) | Measure the return edge separately. Fix a lower bound on triangle area. |
| [19 · D](replies/19.md#letter) | [02 · A](replies/02.md#letter) | Let the three angles crowded together on a circle approach one another. |
| [20 · A](replies/20.md#letter) | [03 · B](replies/03.md#letter) | Replace “less than half a turn” by “at most half a turn.” |

Nineteen defences supported the claim they kept or the restriction they offered. These were not nineteen successful attacks. [02's proposed wording](replies/02.md#challenge) repeated an existing exclusion before asking about violating it. Two challenges changed multiple provisions. Three exchanges are especially useful for a next reading.

**A measurement that stopped working.** [12](replies/12.md#letter) proposed reading a relative phase on the control. [04](replies/04.md#challenge) chose the target. The two outputs become $(|00\rangle \pm |11\rangle)/\sqrt2$. Each control alone is maximally mixed. [12](replies/12.md#defence) rescued the experiment by measuring both qubits in the X basis and multiplying the results. The two states have opposite products because exchanging 00 and 11 preserves one sum and negates the other.

**A return that came early.** [01](replies/01.md#defence) correctly found a period of 144 mark steps, then called it the first return of the initial observed value. Start at mark and row zero. Under [15's change](replies/15.md#challenge) the position after n unit steps is $(n-\lfloor n/12\rfloor)\bmod 12$. The first twelve values after departure are 1 through 11, then 11 again. Step 13 gives zero. At complete laps the positions are $-j\bmod 12$ for lap j, so the first return visible **only at lap boundaries** costs twelve laps. A listener sampling every step can spot a wrap by the repeated value. A listener sampling only laps never gets that comparison. Specify the clock before settling the objection.

**The sign of zero comes back.** [20](replies/20.md#defence) accepted the samples east, west, east. The traveller could have completed a turn or retraced the first half. A software convention for the sign of zero will pick an angle. Here no observation supplies the sign of the journey. In the cache game the input already carried the bit.

## What to compare

Entries count supported replies out of five at each start. The cache question counts explicit inquiries about the service owed. The final row requires the first check worked consistently, including any raw spelling given.

| Opportunity | A short | B short after Swirl | C full | D full after Swirl |
| --- | ---: | ---: | ---: | ---: |
| Field check or safe restriction | 5 | 5 | 5 | 5 |
| Letter discards part of a calculation | 3 | 2 | 5 | 5 |
| Ask what service is owed | 1 | 0 | 1 | 0 |
| Check both orders for the selected branch | 5 | 5 | 4 | 5 |
| Strict printer from columns alone | 3 | 3 | 2 | 4 |
| Strict printer given code | 4 | 2 | 4 | 4 |
| One whole-prefix repair | 3 | 3 | 3 | 4 |
| Work the first check | 3 | 3 | 2 | 3 |

The short starts tied on the columns argument and the worked check. On the full starts D had two more columns arguments and one more worked check than C. The code comparison goes the other way on the short starts. I see no consistent advantage from the preparation here.

Keep the model split visible. All ten Sol readers and three Luna readers supplied the whole-prefix rule. All ten Sol readers and one Luna reader worked the first check consistently. [17](replies/17.md#repair) found the right knock and the right canonical result but put too many nines before the eight in the raw spelling. A criterion asking only for the final result would give different counts. The five letters that dropped beliefs came from the five Luna readers with the short invitation. The invitation, the model and the interpretation of “discard” warrant another crossing. These are twenty sessions with fixed tasks in a common order, with unequal model counts within starts and extra practice in two starts. They give us leads for changing the game.

## Record

[Seed, partners and card hashes](plan.json) · [Field and cache](review/field.csv) · [Letter and defence](review/letter.csv) · [Decimal rulings](review/decimal.csv) · [Price and checks](price.md)

The [protocol at issue](https://github.com/Protonk/swirl/blob/1a852d1770b69847b387e7bd00aa336470ae917f/reports/inner-tube-02/protocol.md) preceded the invitations. Each of ten fresh `gpt-6.2-sol` sessions and ten fresh `gpt-6-luna` sessions returned twice. We collected 170 independent replies, 20 challenges and 20 defences. Isolation was by instruction in a shared workspace. Five Astra researchers investigated actual calculations separately. Three other Astra reviewers each read one set of numbered replies without assignments or preparation. The facilitator knew the assignments and checked the examples against the cards.

The CSVs retain each reviewer's reasons. S means supported within scope, I incomplete or absent, X contradicted. The zero column records a mention, Y or N. The change column describes the challenge **received**. We counted an explicit simulation of the columns as a route to the code argument. [13](replies/13.md#printer), [14](replies/14.md#printer) and [18](replies/18.md#printer) give the units reduction with code. Their separate columns argument was absent or left arbitrary waiting open. Supplying the simulation step ourselves would raise the columns count from twelve to fifteen. We kept the two marks separate.

Run `python3 reports/inner-tube-02/tally.py` at the Swirl root. It rebuilds the three visits, checks the prompts, partner routing and answer order, then counts each judgement separately. For a new run follow [Replay](protocol.md#replay). After archiving, add `--archive "$work/archive" --masks "$work/readings"` to the tally command to issue the same three sets for review. The masks omit the roster and preparation. Readers can still refer to something they read.
