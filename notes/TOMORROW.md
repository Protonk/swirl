# Ask me tomorrow

> If you can tell me exactly what I will say next, can I still surprise you when I say it?

[The slips](AFTER-YOU.md) · [The cut](MEETINGS.md#one-change-of-rule) · [Tables and travellers](TABLES.md) · [Replay](../swirl/tomorrow.py) · [Checks](../tests/test_tomorrow.py)

Start with no tables. Alice has two slips. Dido knows the two openings. Alice puts one slip above the other under a cover. **Which one is on top?** That is the only choice Alice gets.

* Take the slip with the smaller total. On a tie take the top slip.
* Replace its smaller entry by the sum. Say the number you write. Keep that slip until you write on the left. Put it back in its place.
* Compare the totals again.

Dido hears the numbers in order. She gets no names, sides, breaks between speakers or dates. We count words from the end of the preparation. The rule never counts them.

## Nineteen

Give Alice A = `(131,110)` and B = `(3,5)`. We can [make both from six identical slips](#twelve-identical-slips). Try either order under the cover. Dido hears

~~~text
8 13 21 34 55 89 144 233 377 241 372 610 987 613 985 1597 2584 1598 2583
~~~

The two calculations have had no word in common. Dido can play along on her own paper. B has moved thirteen times and A six. She knows every entry.

~~~text
A    (2583,1598)
B    (2584,1597)
~~~

B leads by one on the left. A leads by one on the right.

**Predict word twenty. Will either slip then lead in both columns?**

## Twenty

Either slip must say **4181**. Both would write it on the right. Even if we told Dido which column changed, she would still have two explanations.

~~~text
on top     addition           A             B          who leads?
  A       2583 + 1598     (2583,4181)   (2584,1597)    one each
  B       2584 + 1597     (2583,1598)   (2584,4181)    B in both
~~~

The twenty numbers are the same in both deals. No reading of those numbers can decide the question.

## Twenty-one

The speaker still owes us a word on the left. Subtract 4181 from that word. The remainder is the left entry it kept. Subtract the remainder from 4181 to recover the right entry it replaced.

| Word 21 | Who made 4181? | When did one slip take both leads after 19? |
| ---: | --- | --- |
| 6764 | A kept 2583 and replaced 1598. | Just now, at 21. |
| 6765 | B kept 2584 and replaced 1597. | A word ago, at 20. |

In both cases the speaker now leads in both columns. Dido can date that change. She can also tell Alice which slip she put on top before a word was spoken.

## Twenty-three

The other slip gets the floor. Here is the entire difference the deal will ever make to the words.

~~~text
word      20     21     22     23
A on top  4181   6764   4181   6765
B on top  4181   6765   4181   6764
~~~

After 23, A is `(6764,4181)` and B is `(6765,4181)` either way. Both have finished on the left. Alice still knows which is on top. Will she ever have to consult that fact again?

Write out each slip's private sequence beginning with 4181. After that shared word they interleave strictly. We have `6764 < 6765 < 10945` and `10945 < 10946 < 17709`. Add corresponding terms of those two inequalities to get the next one, and repeat. The totals can never tie again. Someone who goes home with the four numbers in a bag has lost what Dido could tell from their order.

### Let go after each word

Keep the deal and compare totals after **every** replacement. Each time the smaller total goes first, so the slips reach the same two positions at 19 in a slightly different order. Word 20 is again 4181. The other slip still has the smaller total, so word 21 is **4181** too.

Each slip has now moved once since 19. Again there can be no further tie. This time the entire public record agrees. Even an infinitely patient listener cannot recover the deal. Alice made the same choice in both games. We changed how long she kept her hand on the slip.

### Leave the order to Alice

The first nineteen words can be any of the 27,132 interleavings of A's first six and B's first thirteen. Their two lists are disjoint. Given the opening, Dido can still put every number back on its slip. If Alice is free to move either slip after 20, the [same reader](../swirl/dido.py) recognises all three answers. A different word identifies the speaker. A second 4181 puts both calculations in exactly the same state under either history.

We can insist on an answer. Agree before play to **join** the two slips just after word twenty. A join adds left to left and right to right in silence. The other slip contributes exactly 4181 to the next replacement. Dido hears 10945 or 10946. Subtract 4181 twice to recover the kept entry. We had to spend both separate calculations to guarantee this reading while allowing just one word per turn.

## Was there a table?

Try a different agreement. Give Dido the reflection of an ordinary opening, `(5,3)`. In preparation she moves it fourteen times to `(4181,2584)`. She leaves it face down. She knows what she wrote.

* On turn twenty join the speaker to Dido's slip as soon as the speaker writes. Leave the result under the cover.
* On turn twenty-one join that result to the unused slip, then make a replacement.

The quiet pair in the second row below would work as a table. We spend it before anyone sits down.

| Word 20 | Under the cover after 20 | Joined before 21 | Word 21 |
| ---: | --- | --- | ---: |
| 4181 | (6764,6765) | (9348,8362) | 17710 |
| 4181 | **(6765,6765)** | (9348,8363) | 17711 |

Dido subtracts her own total and twice 4181 from the reply. She knows the writer's left entry and that 4181 was written on the right. She can reconstruct both columns of the intermediate sum. The [reader](../swirl/dido.py) takes her slip and two words. It never sees the reveal column.

**Now change the agreement.** Join the speaker to the unused slip first. Add Dido's slip last. The intermediate results are `(5167,5778)` and `(5167,5779)`. Neither is a table. The final slips and both replies are exactly as before, by associativity.

So 17711 explains who made 4181 under either agreement. Only with the first agreement does it establish that there was a table. If the order of joining was private too, no later inspection of those slips can recover it.

Dido can even dispense with the reflected opening. Move two copies of `(3,5)` nine and ten times, join them and move the result three times. Her slip is now `(4037,2440)`. Its left entry still exceeds its right by 1597. The two hidden sums are `(6620,6621)` and `(6621,6621)`. Listen for 17422 or 17423.

## Taking the tables away

Under [the arrival rule](../swirl/tables.py) a traveller can sit only at a table already present. A completed meeting spends a table and restores it, replaces it with one other table, or leaves none. The stock can never increase. With every table removed, each unequal slip can go on adding forever. Even an exact coincidence of spoken numbers causes no contact by itself.

Keep just 55 from [Tables and travellers](TABLES.md) and its two guests. Each cut restores 55, returns the two guests and sends away another `(34,55)`. Each departing slip says 89 next and then strictly larger numbers. The traffic continues, and all meetings are at 55.

Now give the players their ordinary two-slip join back. They have to choose whom to join and when. Without cuts, each such join reduces the number of slips by one. With the cut we can use a finite opening to make arbitrarily many working tables.

### Twelve identical slips

Start with twelve copies of `U = (3,5)`. We have supplied no quiet pair, no mirror and no waiting guest. Write `M` for one move. Each occurrence of U below spends a separate copy. A plus is a columnwise join. The first five copies make the table.

~~~text
X = M( M²(M²U + MU) + MU )     = (99,57)
Y = M³(M³U + U)                = (66,108)
X + Y                          = (165,165)
~~~

The next three make one guest. The last four make the other.

~~~text
A = M⁶U + (MU + U)             = (66,99)
B = M²( M²(MU + U) + U ) + U  = (99,66)
~~~

Move both guests. They say 165, one from each side. The [cut](MEETINGS.md#one-change-of-rule) gives

~~~text
(165,165) + (165,99) + (99,165)
  = (165,165) + (66,33) + (99,66) + (99,165).
~~~

One move on `(66,33)` gives `(66,99)`. We have both guests again, the table is still there, and the departing slip is **33 times U**. We can spend the next twelve departures on the very same instructions. Scaling all entries by 33 preserves strict inequalities, replacements, joins and the cut. Each new working table can do it again.

~~~text
165 → 5445 → 179685 → 5929605 → …
~~~

The preparation moves write numbers strictly above 5 and below 165 at unit scale. The first leg of a return writes 99. At each later scale this leaves all earlier tables behind and reaches the newest table only at the intended arrivals.

There is a connection to word twenty. In the preparation of Y, let the first U move **once** before meeting the second, instead of three times. The result is now `M³(MU + U) = (32,53)`. Join that to X to get `(131,110)`. Keep a sixth U. These are the two free slips of the listening experiment.

### What did we have to supply?

We chose a recipe. The outgoing slips have no instruction to find the other eleven or choose those joins. Let those same twelve slips run separately and they never make the next table. This is a construction the players can carry out, and a control in which it fails.

The [search](../swirl/tomorrow.py) minimizes the number of U slips needed to prepare each ordered pair by moves and joins alone. Both operations strictly increase the total relative to each input. At total n we need only the least costs found at smaller totals. A move keeps the cost and a join adds the two costs, even when its inputs are identical. The initial cost of U is one. Trying every last operation proves the minimum by induction.

For a table at e the targets are `(e,e)`, `(x,y)` and `(y,x)` with `x+y=e` and `x<y<2x`. These are precisely the pre-arrival mirrors on which the cut returns both guests, since its condition is `0 < y−x < x`. Totals through 330 exhaust the three targets for addresses through 165. There are 839 feasible choices of address and guest pair in that range. The first is 58 and costs 20 slips. Only 165 with guests at 66 and 99 attains the least cost of twelve, split five, three and four. This bound covers separate preparations by moves and joins through address 165. No cuts are allowed during preparation.

### Start from the one table we kept

At 55 take `D = (34,55)` and `V = MD = (89,55)`. The following counts use separate departures.

~~~text
157 D +  8 V = (6050,9075)
 13 D + 97 V = (9075,6050)
~~~

Join the two to make `(15125,15125)`. Repeat for the guests. This costs 550 departures altogether. The first new departure is `(9075,15125) = 3025 × (3,5)`. From here the twelve-slip instructions apply unchanged. This bridge is sufficient. We have no minimum for it.

### Can yesterday's travellers interfere?

A spare traveller from a table at scale s follows the Fibonacci numbers times s. To interrupt a later table it would have to say `5 × 33^j` at unit scale for some positive j. Such a Fibonacci number would be divisible by both 3 and 11. Their zero indices are multiples of 4 and 10 respectively, hence the index would be a multiple of 20. Then 41 divides the number too, which is impossible.

The [finite check](../tests/test_tomorrow.py) iterates consecutive Fibonacci residues until the pair returns to `(0,1)`. Modulo 3 the period is 8 with zeros at 4 and 8. Modulo 11 it is 10 with a zero at 10. Modulo 41 it is 40 with zeros at 20 and 40. A repeated pair fixes all subsequent residues. For the bridge, 15125 lies between 10946 and 17711. All later addresses are again multiples of 3 and 11 with no factor 41.

For example, at each stage let the newest table supply the next twelve. Give each older table another round and every spare traveller already on the road another move. Each stage takes finitely many operations. No free traveller need wait forever.

## Choose the word in advance

We can put the question at **any word n from the second onward**. Keep the rule about writing on the left. This construction uses larger piles and allows both `(3,5)` and `(5,3)` in the preparation. Once the openings are known, Alice's only choice is still which goes on top.

Take the closest unequal nonnegative k and l with `k+l=n−1`, k smaller. They differ by one or two. Write $s_j$ for the total of `(3,5)` after j moves and $p_j$ for its larger entry. Turning the opening round leaves both numbers unchanged.

* Join $s_l$ copies into the first slip. For odd k use `(3,5)` throughout. For even k use `(5,3)`.
* Join $s_k$ copies into the second slip, choosing the opening the same way according to l.

After k and l moves respectively each slip has total $S=s_k s_l$ and its larger entry on the left. The larger side changes at each move, so both calculations will be up for comparison there. Once one gets there, the other has the smaller total until it catches up. The rule itself brings them together at word n. The scales are Fibonacci numbers one or two places apart, hence coprime by repeated subtraction. No earlier words can coincide, since a common multiple of both scales must be at least S.

The entries the two speakers would keep differ by exactly one. Indeed the map $(p,s)\mapsto(s,p+s)$ reverses the sign of a two-row determinant. The first two rows are $(5,8)$ and $(8,13)$ with determinant one. For a gap of two places, the third row is the sum of the first two, so the determinant is unchanged. Thus $|p_k s_l-p_l s_k|=1$. The two possible replies of a repeated speaker differ by one at every position.

Call the two possible kept entries a and b, with a smaller. At the tie the slips read `(a,S−a)` and `(b,S−b)`. Each leads in one column. Whoever writes S first takes the lead on the right. The larger left entry stays where it was until word n+1. So we get the very same question about the two leads. The two replies `S+a` and `S+b` exchange places at words n+1 and n+3. After that the same interleaving proof applies, starting with `S+a < S+b < 2S+a` and `2S+a < 2S+b < 3S+2a`.

~~~sh
python3 -m swirl.tomorrow
python3 -m unittest -v tests.test_tomorrow
~~~

**For the next player.** Can the numbers on the outgoing slips choose even one of the joins in the twelve-slip construction? Give the players the same stock and take the recipe out of their hands. Where do they get their first appointment?
