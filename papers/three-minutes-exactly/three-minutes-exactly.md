# Three Minutes Exactly

**Abstract.** Two stellar equilibria can agree in mass, radius and exterior field and differ in radial stability. We keep one feature of an unstable mode and give Alice a row of grains. She can prepare it to survive any prescribed sequence of pushes. A change to the last push on the order slip changes the initial position of every grain. The same change made by hand during the round has a different effect.

> What would a star look like in a universe where P = NP?

Alice offers Dido two stars. She gives her the radius and as many readings of the static gravitational field outside as she likes. They agree. Squeeze one star a little and it rings. The other has a radial disturbance that grows.

Here is one way to make the offer. Use the relativistic equation of state (84) of Chavanis and Harko. Allow Alice to choose the material constant $K$ separately for each interior. Write $R_*=\sqrt{K/(2\pi G)}$, $M_*=c^2R_*/G$ and $\sigma=K\rho_c/c^2$ for the scaled central density. Integrating out to zero pressure gives the following two solutions, rounded.

| Interior | $\sigma$ | $R/R_*$ | $M/M_*$ | $GM/(Rc^2)$ |
|:---|---:|---:|---:|---:|
| A | 0.300808 | 2.035384 | 0.305308 | 0.150000 |
| B | 17.0365 | 1.227625 | 0.184144 | 0.150000 |

Take $K_B/K_A=(2.035384/1.227625)^2$ to the displayed precision. The radii match, so the common compactness matches the masses as well. The vacuum metric outside depends only on the mass at a given radius. Yet the first mass peak, where the authors find the onset of radial instability, lies between the two at $\sigma\simeq0.398$.

Ask Alice to keep the second star looking quiet for three minutes exactly. A growing contribution $A e^{\gamma t}$ stays below $\epsilon$ in magnitude through time $T$ if $|A|<\epsilon e^{-\gamma T}$. Each extra doubling time costs one more binary place of precision in $A$.

Give Alice all the places she wants. Give Dido one push per minute.

## A grain of the star

Keep just the doubling. Mark a strip in eighths from 0 through 7. Put a grain on a mark. At each knock Dido gives a bit $d$. Move the grain from $k$ to $2k-8d$. Off either end loses.

Dido announces `010`. Where should Alice put the grain? Now Dido amends the order to `011`. How late can she do that?

~~~text
pushes       start     after 1     after 2     after 3
 010           2          4           0           0
 011           3          6           4           0
 011           2          4           0          -8
~~~

On the lower half only a zero works. On the upper half only a one works. A successful move consumes the leading binary digit of the position. For $T$ knocks use $2^T$ marks and replace 8 by $2^T$ in the rule. **Every order works. Each has exactly one starting mark.** Write the order itself in binary.

<!-- page break -->

## Where do the pushes come from?

Take another grain. Give it two contacts. Each reads 0 on the lower half of a neighbour’s strip and 1 on the upper half. Both may touch the same neighbour. The push is 1 unless both contacts read 1. Read all contacts before moving anything.

Put five grains in a row. Dido pushes the first. Each of the others puts both contacts on its predecessor, so it needs the opposite word to stay on its strip.

~~~text
                         starting marks
pushes at this end       I    II   III   IV    V
         010             2     5     2    5    2
         011             3     4     3    4    3
~~~

Make the row a million grains long. Change the last push on the order slip. **Every grain must move before the first knock.** Change it with your hand on the last knock instead. Only the first grain falls off.

Take Dido’s hand away. Let both contacts of the first grain touch the last. Dido can put a card marked “penny” next to whichever grain she likes. It gets its pushes the same way as the others.

Try four grains for three knocks. Pick a working preparation uniformly. Listen to just the penny, reading its upper or lower half before each move. How much of the room can you hear?

An even ring of $n$ grains has $2^T$ surviving preparations. Choose one word and alternate it with its complement all the way round. An odd ring has none. With four grains, eight of 4,096 preparations survive. Among the survivors every grain taken alone gives a full tape of fair independent tosses. From any one tape and the wiring you can write down every other toss in the room.

Try a hundred grains for three minutes, one knock per second. Set the hundred marks independently and uniformly. The chance of lasting the round is $2^{180}/2^{18000}=2^{-17820}$. How long did it take you to arrange it?

## Give Dido her penny back

So far a child with a pencil could have done Alice’s job. Rarity alone made a poor argument for difficulty. Keep the grain, its two contacts and the rule for a push. Let Dido choose the wiring.

Hand Alice a working arrangement. Point to one grain and ask for the other face on the last knock. Guarantee that it can be done. Alice may reset grains before the first knock. She pays one penny per grain whose starting mark changes, however far she moves it.

What is the least she has to pay? Try pricing the penny in Dido’s hand by the same rule as the star.

## Sources

P. H. Chavanis and T. Harko, [*Bose-Einstein Condensate general relativistic stars*](https://arxiv.org/pdf/1108.3986v1#page=12), equations (50)–(54), (61)–(64), (84)–(90) and Figs. 7 and 9. For the growing mode see [Kokkotas and Ruoff, §2](https://www.aanda.org/articles/aa/pdf/2001/05/aa10245.pdf#page=3).

[Swirl’s calculation](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/reading/README.md#10-two-stars) uses radial steps 0.001 and 0.0005. Run `python3 condensate.py` for the equilibria and `python3 grains.py 010` for the row. The contact rule is our addition to the game.
