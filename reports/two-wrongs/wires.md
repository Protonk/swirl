# What did the shared penny pay for?

Take the exact clocks submitted by [03](../monty-01/again/replies/03.md#missing) and [05](../monty-01/again/replies/05.md#missing). Exchange the names 2 and 3 on the plugs **and** sockets of 05. Run 05 on each of the eighteen slips. Every knock is where it was.

Now plug 03 into 05.

## Six slips

Use [the three studios](../../papers/what-time-is-the-goat/what-time-is-the-goat.md). Fix prize C and door B. The six equally likely slips in order are CB0, CB1, CB2, CC0, CC1, CC2. The second letter names the probe. Studio One waits if the probe found the prize. Two waits on ticket zero.

03 sends 334222. Its receiver makes One wait on 2 and Two wait on 3. The original 05 sends 444223. Its receiver makes One wait on 2 or 3 and Two wait on 2. After the exchange it sends 444332 and Two waits on 3.

| Sender → receiver | Both late | One alone | Two alone | Neither | Wager over six |
|---|---:|---:|---:|---:|---:|
| Alice | 1 | 2 | 1 | 2 | 0 |
| 03 → 03 | 0 | 3 | 2 | 1 | 0 |
| 05 → 05 with either naming | 2 | 1 | 0 | 3 | 0 |
| 03 → original 05 | 3 | 2 | 0 | 1 | 1 |
| Original 05 → 03 | 0 | 2 | 1 | 3 | 1 |
| 03 → renamed 05 | 2 | 3 | 0 | 1 | 4 |
| Renamed 05 → 03 | 0 | 1 | 2 | 3 | −4 |

[The customer's wager](../../figures/in-plain-sight.md#a-wager-on-the-wire) pays $(-1,2,-3,0)$ in column order. The two original crossings both pay. Matching Alice forces the probability of crossing to zero. Then the first column forces equal use of the matched clocks.

After renaming, the last two **whole rows** average to Alice's. So do the two matched rows. Exchange B and C for the other door. On A both clocks use the same 0 and 1 for the same tickets. Three always reads the A flag correctly. That accounts for the entire distribution of prize, door and all three knocks.

Let $a,b,c,d$ be the weights of 03 → 03, 05 → 05, 03 → 05 and 05 → 03. Take nonnegative weights of positive total, chosen independently of the slip. After renaming, zero expected payment forces $c=d$. The first column then gives $a=b$. These conditions suffice. Alice and Dido can each toss a fresh private fair penny before every play and use their own result. **They can even arrange to disagree every time**, choosing the two crossings equally often in law.

The customer sees neither choice. Sorting by sender and receiver exposes the errors immediately. No claim here requires identifying a particular physical penny.

## How much may the customer see?

Hold 03 fixed. Rename all five symbols of 05 the same way at both doors. Write the new names of 0, 1, 2, 3, 4 in that order. There are 120 permutations. For each separately, ask for a payment with mean zero on Alice and either matched clock and **positive** mean on either crossing.

| Record for settling a wager | A wager exists | Some crossed plays can be hidden |
|---|---:|---:|
| Only One and Two, at prize C and door B | 101 | 19 |
| Prize, door and all three knocks | 118 | 2 |

### The small record

Let $x$ count the occasions One waits in excess of three, and $y$ those when Two waits in excess of two, per six slips. Ignore Three even if it is wrong. A price for each of four outcomes has two independent linear constraints from the matched rows. Alice is their average. The two independent centred prices for One and Two span the remaining space. Every permitted wager therefore pays $s x+t y$ over six. In particular the old one pays $2x-3y$.

[The count](replay.py) finds integer prices $s,t$ between −5 and 5 for 101 permutations. In 14 of the others a crossing has $(x,y)=(0,0)$. In five the two vectors point in opposite directions. Either fact precludes a strict gain on both, at any real prices.

There is a positive construction for all 19 failures. Use the zero vector if available. Otherwise mix the crossings with weights proportional to the **other** vector's $|x|+|y|$. The two marginal counts are now correct. For each excess joint delay in this combined book add one copy of the matched 03 book. For each shortfall add a matched 05. With total, both margins and intersection fixed, every column is right. The replay checks all four columns in each of the 19 constructions.

### The full record

* In 108 permutations a symbol crosses the boundary between the two used on A and the three used off A. Either crossing sometimes makes Three wait at prize C and door B. Pay for that event.
* Six permutations keep the boundary and swap 0 and 1. On A at door B, each crossing makes Two wait twice in three instead of once. Pay the indicator of that delay less a third.
* The six remaining permutations fix 0 and 1. Four admit the following prices on the small record.

| New names | $s$ | $t$ |
|---|---:|---:|
| 01234 | 2 | −3 |
| 01243 | 0 | 1 |
| 01423 | −2 | −3 |
| 01432 | 0 | −1 |

For **01324**, the exchange above works. For **01342**, the crossed books are exactly the two matched books in reverse order. Even a fixed sender and a fair choice of receiver suffice. The replay compares all eighteen slips for each matched machine and counts the complete records on every crossing.

Try **10324** to see why the two counts differ. It has the same crossed rows as 01324 at C,B. On A the two crossings both wait too often in Two. A customer who gets the longer receipt can collect.
