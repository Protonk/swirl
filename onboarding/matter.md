# Three minutes exactly

**What would a star look like in a universe where P = NP?**

Alice offers Dido two stars. She gives her the mass, the radius and as many readings of the static gravitational field outside as she likes. They agree. Squeeze one star a little and it rings. The other has a radial disturbance that grows.

[Here are two such equilibria](../reading/README.md#10-two-stars) in Chavanis and Harko's model. We let Alice vary what the stars are made of. Suppose she has to keep the second one looking quiet for three minutes exactly. A growing contribution $A e^{\gamma t}$ stays below a tolerance $\epsilon$ in magnitude through time $T$ if $|A|<\epsilon e^{-\gamma T}$. Each extra doubling time costs one more binary place in the preparation.

Give Alice all the places she wants. Give Dido one push per minute.

## A grain of the star

Keep just the doubling. Mark a strip in eighths from 0 through 7. Put a grain on a mark. At each knock Dido gives a bit $d$. Move the grain from $k$ to

$$
2k-8d.
$$

Off either end loses. Dido announces `010`. Where should Alice put the grain? Now Dido amends the order to `011`. How late can she do that?

~~~text
pushes       start     after 1     after 2     after 3
 010           2          4           0           0
 011           3          6           4           0
 011           2          4           0          -8
~~~

On the lower half only a zero works. On the upper half only a one works. A successful move consumes the leading binary digit of the position. Give the strip $2^T$ marks for $T$ knocks and replace 8 by $2^T$ in the rule. **Every order works. Each order has exactly one starting mark.** Write the order itself in binary.

Cover the last push until after setup. Even with unlimited time before the round, Alice cannot prepare one mark for both endings.

## Where do the pushes come from?

Take another grain. Give it two contacts. Each reads 0 on the lower half of a neighbour's strip, 1 on the upper half. Both may touch the same neighbour. The push is 1 unless both contacts read 1. Read all contacts before moving anything.

Put five grains in a row. Dido pushes the first. Each of the others puts both contacts on its predecessor, so it needs the opposite word to stay on its strip.

~~~text
                         starting marks
pushes at this end       I    II   III   IV    V
         010             2     5     2    5    2
         011             3     4     3    4    3
~~~

Make the row a million grains long. Change the last push on the order slip. **Every grain must move before the first knock.** Change it with your hand on the last knock instead. Only the first grain falls off.

Now take Dido's hand away. Let both contacts of the first grain touch the last. Dido can put the card marked “penny” next to whichever grain she likes. It gets its pushes the same way as the others.

Try four grains for three knocks. How many of the $8^4$ preparations work? Pick one of the working preparations uniformly. Listen to just the penny, reading its upper or lower half before each move. How much of the room can you hear?

An even ring of $n$ grains has $2^T$ surviving preparations. Choose one word and alternate it with its complement all the way round. An odd ring has none. With four grains, **eight of 4,096** survive. Among the survivors every grain taken alone gives a full tape of fair independent tosses. From any one tape and the wiring you can write down every other toss in the room.

Try a hundred grains for three minutes, one knock per second. Set the hundred marks independently and uniformly. The chance of lasting the round is $2^{180}/2^{18000}=2^{-17820}$. How long did it take you to arrange it?

## Give Dido her penny back

So far a child with a pencil could have done Alice's job. Rarity alone made a poor argument for difficulty. Keep the grain, its two contacts and the rule for a push. Let Dido choose the wiring.

Hand Alice a working arrangement. Point to one grain and ask for the other face on the last knock. Guarantee that it can be done. Alice may reset grains before the first knock. She pays one penny per grain whose starting mark changes, however far she moves it.

**What is the least she has to pay?**

If $\mathsf P=\mathsf{NP}$, one algorithm can hand her the cheapest preparation for **every** arrangement, **every** wiring and **every** choice of which grain to call the penny, in polynomial time. Even requiring this only for three knocks, with both faces guaranteed possible, implies the equality in return.

[Try to turn a penny for five cents. Then see why the claim goes both ways.](search.md#turn-a-penny-for-five-cents)

Run `python3 grains.py 010` from the root. Supply your own word. The [experiment](../grains.py) also closes the four-grain ring and prices two different wirings.
