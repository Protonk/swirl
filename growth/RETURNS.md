# Two doors, one clock

[Open the player](returns.html) at meeting 598. Move Dido’s door one thousandth along the numbered scale. Every receipt through this meeting agrees, down to the last digit.

Give each return another division of size **(2)**. Now rebuild both from the receipts and try again.

[Can one preparation carry several joins?](ONE-FLOW.md) Two shutters with the same mean date can print one calculation’s receipts on the other calculation.

## What returns

Take [Landfall’s rule for one division][repair]. Taking $a$ squares acts on the tail by $H_a(t)=(2-t)/2^a$. Read a list of divisions from the right and stop with tail zero. Print the number of squares spent and the stopped value.

| First job | Second job | Stopped after both | Append the same $(2)$ |
|---|---|---:|---:|
| $(2)$ | $(2)$ | $3/8$ | $13/32$ |
| $(2)$ | $(1,1)$ | $3/8$ | $11/32$ |

Each individual job costs two and returns $1/2$. Even after the first two jobs have been joined, the second one has yet to show which way it acts.

A history of $m$ divisions costing $S$ acts by $v+dt$ with $d=(-1)^m 2^{-S}$. Each division reverses the interval and shortens it by its own factor. Plug the second job into the first and keep the result available for another job.

$$
(v,d)\circ(w,e)=(v+dw,de).
$$

The empty job is $(0,1)$. Substitution gives the same result under either grouping. The second job’s $e$ first enters the value on a later continuation. At fixed cost, one bit beyond the receipt suffices. Splitting the last count $a\ge2$ into $a-1,1$, or undoing such a split, keeps the receipt and reverses the interval. Any positive tail separates the partners. The control always rebuilds the increasing one.

## Who gets the next turn?

Take [three points, two keepers and one clock][clock]. Label the launch 1, Alice $X=5/4$, Dido $Y=7/4$ or $1751/1000$. The triangle has sides

$$
\log X,\quad \log(Y/X),\quad \log(2/Y).
$$

All three are positive and less than half the perimeter $L=\log 2$. The player draws this perimeter round a dial. The threads inside join earlier pairs of meeting points.

Eve travels by way of Alice and her companion by way of Dido. They leave together and pass through one another. At uniform speeds their respective lap times are $a=\log(4/3)$ and $b=\log(3/2)$. At reunion they have jointly travelled one perimeter. Eve has covered $Lb/(a+b)=b$. Hence [the meeting label][walk] advances by multiplication by $3/2$, halving at 2. Neither door is a meeting point since its reduced numerator has a prime other than 2 or 3.

**Each door gets exactly one visit between reunions.** The two journeys partition the rim. A visitor brings the order decided at the last reunion, collects the keeper’s reply and keeps it covered till the next. Both replies may come in the same pocket. First and second refer to the order of composition. Either can arrive earlier.

Start with Alice first. At each door Eve calls for $(2)$ and her companion calls for $(1,1)$. At reunion join the jobs in the appointed order, then append that block to the whole computation so far. Print the new value to one more hexadecimal place. A final 6 puts Alice first on the next trip. A final A puts Dido first. This choice of wiring is ours.

The Python experiment gives the two doors separate calendars. After $i$ visits from Eve and $j$ from her companion, at label $z$, compare the two next arrivals

$$
a(i+\log z/L),\qquad b(j+1-\log z/L).
$$

Eve comes first exactly when $z2^i<(3/2)^{i+j+1}$. The [browser](returns.js) instead follows both journeys and tests which arc contains each door. Only the drawing rounds positions.

## Dispense with the ledger

Start both pennies tails up. Each keeper turns her own penny for Eve. **Whoever goes first sends the face after the turn. Whoever goes second sends the face from before.** At reunion compare the two messages. If they agree, Dido goes first next. Otherwise Alice does. Send that one reply to both doors.

Here is why this works. Let $p$ be the old receipt in units of its last place. The old action is increasing when the two old faces match, since every visit by Eve contributes one reversal and every other visit contributes two. The block stops at $3/8$ if Eve visits the first keeper and $5/8$ otherwise. In the new units the receipt reads

$$
16p\ \mathbin{\pm}\ \begin{cases}6&\text{Eve at the first door},\\10&\text{otherwise}.\end{cases}
$$

Use plus for matching old faces. The residues of $-6,-10$ are $10,6$. The last digit is therefore A exactly when the first keeper’s new face matches the second keeper’s old one. This proves the order rule for every visitor sequence. The pennies run the orders alone. Printing the exact value still costs a growing register.

**The orientation has an address.** At any reunion Eve has made some whole number of laps, followed by a piece from launch to the meeting. The laps contribute equally at both doors. The piece contributes one extra visit at Alice exactly when the meeting lies between Alice and Dido. This is exactly when the two pennies differ and the returned action is decreasing.

Neither keeper has to ask which way the action points. Neither sends that answer. Give each the reply on the next visit. With her previous visitor in mind, each can now say something about the trip.

| Previous role | End she can locate | Between Alice and Dido exactly when |
|---|---|---|
| First | Departure | Eve came and Dido is next, or the companion came and Alice is next |
| Second | Arrival | The same test |

Indeed, undo the first keeper’s turn in the comparison to compare the two old faces. Perform the second keeper’s turn instead to compare the two new faces. Each keeper knows the one visitor her operation requires.

## One meeting, twice reported

The two placements give identical visitors through trip 597. At 598 Eve visits Alice in both. She visits Dido only in the first. Alice is first, so the block returns $3/8$ in both. The meeting label is about $1.750267$, between the two placements. The two computations have spent 2,392 squares apiece.

* Append $(2)$ to each copy. The resulting values differ by exactly $2^{-2392}$.
* Let play continue. On trip 599 Alice is still first and sees Eve again. The two values move by $+3/8$ and $-3/8$ in units of $2^{-2392}$. Alice goes first on trip 600 in the first world, Dido in the second. Holding **both** new visitors fixed across worlds also gives this split.
* In the second world alone, rebuild the register at 598 while preserving every digit. The penny post continues to name Dido for trip 600. The rebuilt ledger names Alice.

On visit 599 Dido can place the arrival of trip 598. On visit 600 Alice can place the departure of trip 599. **They have located the same meeting.**

## Make the join in Toromi

For any two rational actions prepare this initial field in [Toromi’s convention][fourier].

$$
u=(0,\ 4w\cos x+4e\cos 3x,\ d\sin y+v\cos(x+y)).
$$

It is real, mean zero and divergence free. The nonlinear product has only a vertical component and no dependence on the vertical coordinate, so pressure projection leaves it alone. In the vertical derivative the Laplacian supplies $-2v\cos(x+y)$. Multiplying $-d\cos y$ by the middle component supplies cosine amplitudes $-2dw$ and $-2de$ at $(1,1,0)$ and $(3,1,0)$. The derivative of the other vertical term contributes sines. Taking minus the real Fourier coefficient at each selected key gives **both entries of the join**.

The [Lean client](Returns.lean) uses Toromi’s full unforced right-hand side at viscosity one. It checks the two readings for arbitrary rational inputs, associativity, the increment and the two keepers’ tests.

Give the examiner considerably more. For the first join in the opening table, at **every signed Fourier key**, report the energy, its instantaneous rate of change and half the squared norm of the velocity derivative coefficient. With $U=\hat u(k)$ and $A=\widehat{\partial_t u}(k)$ these are

$$
\tfrac12|U|^2,\qquad \operatorname{Re}(\overline U\cdot A),\qquad \tfrac12|A|^2.
$$

All three agree everywhere. For instance at $(3,1,0)$ the initial coefficient is zero, while the vertical derivative is $-1/16$ in one run and $+1/16$ in the other. Lean checks the union of the supports. Outside it all three readings vanish. Even with the stopped value $3/8$ this record fails [Toromi’s decoder test][records] for the third value, $13/32$ or $11/32$.

Here each join prepares a fresh polynomial and reads its initial derivative. We choose the encoding, the two receivers and the reuse of the results. The perimeter supplies the clock. [The same mean date](ONE-FLOW.md) puts a prescribed finite list into one flow and compares two ways to integrate the readings over an interval.

## Replay

From the Swirl root, use Python alone.

~~~sh
python3 -m growth.returns
python3 -m growth.returns --door 1751/1000 --meetings 600 --last 5
python3 -m growth.returns --door 1751/1000 --meetings 600 --last 5 --rebuild-at 598
python3 -m unittest -v tests.test_returns
~~~

[Tests](../tests/test_returns.py) compare all 16,129 ordered pairs of nonempty histories of cost at most seven per history with direct substitution. They try all 4,096 visitor tapes of six trips and check two local answers against the rim through 1,024 visits at four placements. With Node and Rust, `python3 -m growth.check` includes both browser worlds through 1,024 meetings.

For [Toromi at d057c9b][toromi] use the sibling checkout and its built Lean library. The first command runs both 600-meeting calculations using the full Fourier routine at every join.

~~~sh
python3 -B -m growth.returns --toromi ../toromi
src="$PWD/growth"
(cd ../toromi/formal && lake env lean -DwarningAsError=true -R "$src" "$src/Returns.lean")
~~~

**Try a different order.** Let both keepers send their faces after turning. Which meeting can they now locate, and on which trip do the two rules first disagree about who goes first?

[repair]: https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/what-must-be-put-right/WHAT-MUST-BE-PUT-RIGHT.md
[clock]: https://github.com/Protonk/widdershins/blob/a9358cefa6528a16d57ace0c478036afd3bcfde8/notes/clocks-and-references.md
[walk]: https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md
[toromi]: https://github.com/Protonk/toromi/tree/d057c9b6ae80e2086d0f9bee5a69ebe109687915
[fourier]: https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/spec/conventions.md
[records]: https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/formal/Toromi/Records.lean
