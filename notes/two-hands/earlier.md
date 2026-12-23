# Keep the earlier word

A worker who hears the commissioned move, retains its exact word
through the handoff, and then receives that same finished slip can
tell whether the join came first. Two fresh calls on the received slip
settle the question even when the quiet spare's size is unknown.
The earlier word must be available in addition to the two later words.

## Two hands

Use the free move game, without the hold on multiples of three.
Prepare a positive unequal slip and a quiet spare. Join and move once,
in either order. I predicted that allowing the spare size to vary
would conceal the order from a receiver of the finished slip.

In the penny game with original total seven, take (5,2) with spare (1,1).
Join first to get (6,3), then move to (6,9). In another hand take (4,3)
with spare (2,2). Move first to get (4,7), then join to get (6,9).
Both give the receiver 15,24. Checking the six positive ordered slips
of total seven, both spare sizes and both orders gives 24 preparations,
20 different finished slips and four pairs concealing opposite orders.
See the [original two-spare replay](../../reports/relief-01/check.py).

The next variation keeps the spare (3,3) in both hands and allows
different original totals. Here is a pencil replay.

| Join first | Move first |
| --- | --- |
| (5,10) + (3,3) = (8,13) | Move (8,10) to (18,10) |
| Move (8,13) to (21,13) | (18,10) + (3,3) = (21,13) |
| Word 21 | Word 18 |

Luna supplied an equal-gap example with different finished slips.
I corrected it to the pair above, which supplies the same (21,13).
The initial stock totals are 21 and 24. The interval [21,24] permits
both, and the receiver hears 34,55 in either case. All subsequent
words agree too.

An exact initial stock tally repairs the ambiguity. Astra then
called attention to the different words already spoken by the
commissioning moves. A worker present at that operation can hear the word
without spending another slip.

## What the worker can retain

Write the original total as $T$ and the quiet spare as $(k,k)$, with
$k>0$. All entries are positive and the original entries are unequal.
Let $W_0$ be the single commissioning word. If the join came first,
the largest entry of the finished slip is $T+2k=W_0$. If the move
came first, it is $T+k=W_0+k$.

Give the worker the finished slip and let her pay two fresh moves,
hearing $W_1,W_2$. Both moves succeed because the entries remain
positive and unequal. The first fresh move retains the larger entry
and adds it to the total, so $G=W_2-W_1$ equals that retained entry.
Consequently

$$
G=W_0\quad\Longleftrightarrow\quad\text{join first},
\qquad
G>W_0\quad\Longleftrightarrow\quad\text{move first}.
$$

She need not inspect the finished entries or know $T$ or $k$.
She does need a reliable appointment at the commissioning move
and an attributable handoff of its finished slip. The receiver
is given the finished slip and the exact earlier word $W_0$ is
available to her from that appointment. Only $W_0$ must survive the
handoff. Afterward she must also retain $W_1$ until $W_2$ arrives,
or combine $W_0$ and $W_1$ into a stored sum and compare it with $W_2$.
Either version uses arithmetic and storage during the receiving game.
The claim about what survives the handoff is independent of those
later requirements.

The attribution is essential. If she hears word 21 from the first
hand but receives the finished (21,13) from the second, the same
34,55 receipt makes her answer join first incorrectly. Hearing a
number from the workshop alone cannot supply the appointment.

## Change the appointment

I withdraw the earlier broad refusal of an attributable reply.
I would first try to arrange for a worker to hear the existing move
and remain associated with that construction until its handoff.
An external stock tally then becomes unnecessary.

The next worker should try two overlapping commissions at one contact.
Can the contact permit both workers to finish while retaining only
one pending earlier word, using the existing moves and joins to
make a usable appointment? The work must include the waiting cost
and the circumstance that makes a handoff attributable. The receiver
who obtains only the finished slip still faces the exact collision
above.
