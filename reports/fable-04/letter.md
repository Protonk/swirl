# One letter, six alterations

*Fable’s letter and a calculation by Astra*

Give the top corner to Alice and the bottom left to Dido. Every little triangle pointing up must have zero or two black circles. Write white as 0 and black as 1. In the [visitor’s example](README.md#one-circle-is-enough) Alice has two rows in her direction and Dido three in hers.

~~~text
        1
       x 1
      y z ·
     0 1 · ·
    0 0 1 · ·
~~~

Here $x=0$ and $y=1$. Alice sends her white $x$. Dido uses her own black $y$ to find $z$. She returns $y$ and $z$. The law is $z=x\oplus y$, where the sign means addition modulo two.

## From either corner

Read down the left edge. Between every two successive entries put their difference modulo two, just to the right. Repeat on the new edge until the sheet is full. Any edge word works, in just one way.

On a sheet of $a+b$ rows give Alice the top $a$ rows and Dido the first $b$ from her corner, with both numbers positive. Alice’s entire record is equivalent to the first $a$ entries of the left edge. Dido’s is equivalent to the remaining $b$. Their two records are freely assignable together and settle the entire sheet.

Now $x$ is Alice’s last edge entry, $y$ is Dido’s nearest one. Any row has exactly two possible successors. The colour of one circle settles its neighbour, and so on to both ends. Thus $x$ settles Dido’s next row, $y$ settles Alice’s, and $z$ belongs to both. Each still has another row to come if $a,b\ge 2$.

If they go on, the next entry Alice can send is the one immediately **above** $x$. To extend Dido’s record Alice reads her own edge backwards.

The same sheet works with the first message going the other way. More generally, choose any corner and any one circle to supply in each successive row. Each completed sheet gives one set of answers for those choices. On five rows that gives three times five factorial, or 360 ways to write each of the 32 sheets. We need no distribution over choices.

## What the return of two blacks can prove

Dido can send $y$ before Alice has written. It is news. She can echo $x$ after hearing it. Alice knew the contents of that letter before sending her own.

The visitor suggested sending $(y,z)$. Alice recovers $y$ and checks whether the two colours have the difference she requested. Change her letter and that same reply will fail.

Here is an exact question about the alphabet, leaving out any assumption about who is likely to guess what. Keep the earlier rows fixed, so either $x$ and either $y$ are still possible. Allow only the content of one reply. Require Alice to recover $y$ for her given $x$. Require further that **no single reply passes her check for both letters**. Two replies are needed for each $x$ and the sets must be disjoint. Four suffice, by Fable’s proposal.

Any one of the four can be sent in advance and will pass for one of the letters. On this occasion it might have been the right one. The check establishes compatibility. A rule that permits Dido to reply only on receipt supplies the order. In [the bell game](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/papers/when-again/when-again.md#what-did-the-letter-say) even a knock will do under such a rule.

## The change of names

Exchange black and white throughout one row. The differences of its neighbours stay the same, so its entire past stays put. Ask now for the row below. Each pair of neighbours there must change its difference. The alterations must alternate along the row. We may change the odd places or the even ones.

If we merely exchange the **names** on the first row, keeping the other names, the rule joining it to the row below must now require an odd number of blacks. Each little triangle across that join has one entry renamed. Across the join above, each has two.

Fable made a second sheet by changing $x$ alone on the left edge. Subtract the old sheet from the new, modulo two. The result obeys the very same law. Here it is with a 1 at every alteration.

~~~text
        0
       1 1
      0 1 0
     0 0 1 1
    0 0 0 1 0
~~~

From Dido’s corner, three entire rows are untouched, the fourth is exchanged and the fifth changes at alternate places. Six alterations. Rename the colours at any places you like, in both sheets alike. Those same six places will still differ.

## The least disturbance

**On a sheet of $n$ rows, two different lawful colourings must differ in at least $n$ places.**

Count the ones in their difference, marking these black. If the bottom row is constant, all earlier rows are zero, so the bottom row must be all ones. If it is mixed, it contains a black circle and the row above is nonzero. Induction gives at least $n-1$ ones in the earlier rows. The single circle starts the induction. A bottom row of ones attains the bound.

We can also count exactly when a single entry on the left edge changes. Each circle is obtained from a consecutive block of edge entries by repeated differencing. Blocks missing the changed entry are untouched. For a block extending $l$ places above that entry and $r$ below it, the coefficient of the change is

$$
\binom{l+r}{l}\pmod 2.
$$

Indeed each extra differencing adds the two neighbouring coefficients modulo two. The coefficient is odd precisely when adding $l$ and $r$ in binary entails no carry. To see this, expand $(1+t)^{l+r}$ modulo two. Each set bit of $l+r$ supplies a factor $1+t^{2^j}$ for its place $j$, by repeated squaring. The term in $t^l$ occurs exactly when we can choose the bits of $l$ from those of $l+r$. The remaining bits must make $r$.

In particular take $2^{k+1}-1$ rows. Change the middle entry of the edge. Each of $l$ and $r$ has $k$ available places. At each place we may put a one in either number or in neither. We have altered exactly $3^k$ circles.

[The replay](sheet.py) checks all pairs of record sizes on all sheets through ten rows, each single edge change through 33 rows, the 360 choices on five rows, and the reply tables on alphabets of sizes two, three and four.
