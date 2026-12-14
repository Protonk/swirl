# Penny For Your Thoughts?

Adam · [Illustrated edition](penny-for-your-thoughts.pdf)

> Alice reads a clock twice without letting any time go by. Can Dido tell?

They meet once a minute. The clock keeps perfect time. On their first visit the hand points halfway between 0 and 1. On their next visit it points halfway between 1 and 2, and so on. Alice has agreed to give Dido whole minutes.

On each visit Alice tosses a coin. Tails, read the lower mark. Heads, read the higher. She subtracts the reading she opened with a minute ago, writes the difference on a slip and hands it to Dido. This closes the minute.

Now she has to open the next one. She could use the reading she has just taken. Or she could look again. The hand would be in exactly the same place and she would have to toss again.

Try opening at 0 when the hand points to $0.5$ and closing at 2 when it points to $1.5$. A minute has passed. Alice owes Dido a slip saying 2.

**Give Alice a penny.** She tosses it once at the outset and keeps it under her hand. Her other coin does all the work of reading the clock. All tosses are fair and independent.

- If the closing toss disagrees with the penny, use the closing reading again. Leave the penny alone.
- If they agree, take a second reading. Open with it and set the penny to the face the second toss showed.

At the first meeting Alice follows the same rule and has no slip to give. Dido sees neither coin. Here are the first two slips. Fill in the four readings.

~~~text
hand         0.5           1.5          2.5
reading      open ?    close ?  open ?    close ?
slip                   0                   0
~~~

> Which way up was the penny just before the middle meeting? And just after?

> What would you say to Alice if she handed you a third zero?

## May I have my penny back?

The first minute opened at 1 and closed at 1. The second opened at 2 and closed at 2. So at the middle meeting Alice read the lower mark, then the higher. Her first toss was tails. She could only have tossed again if the penny was tails too. She left it heads up.

At the next meeting the closing toss was tails again. This time the penny disagreed. Alice had to open at 2. Her next reading is at least 3.

If she gives you a third zero, ask her where she got the other penny.

**Let her have it.** Give Alice $d\ge1$ pennies, toss them independently at the start, and put them in a row. Consult one at each meeting, in order, going back to the first after the last. A second toss at a meeting still belongs to that meeting's penny. Dido knows the arrangement but hasn't been told how many pennies there are.

Number the meetings from zero. At meeting $j$ the hand points to $j+\tfrac12$. Write $X_j$ for the closing bit and $Y_j$ for the opening bit, with tails 0 and heads 1. The readings are $j+X_j$ and $j+Y_j$. Thus the slip for minute $j\ge1$ reads

$$
             C_j=1+X_j-Y_{j-1}.
$$

Let $Z_j$ count tails in the row just before meeting $j$. If the two readings differ, the old face agreed with $X_j$ and the new one is $Y_j$. If they agree, no face changes. In either case

$$
 Z_{j+1}-Z_j=X_j-Y_j.
$$

Add the closing bit to the number of tails. Call the result $H_j$. Substituting for $Y_{j-1}$ gives

$$
 C_j-1=H_j-H_{j-1},\qquad
 \sum_{j=a+1}^{b}C_j-(b-a)=H_b-H_a.
$$

Let Alice go on for a year. Since $0\le H_j\le d+1$, the total for any stretch is right to within $d+1$ minutes. In particular she cannot send $d+2$ consecutive zeros.

**Take the pennies away.** Give Alice a fresh fair toss at each meeting to decide whether to read again. Call this the free clock. Now the error over $m$ minutes is

$$
            X_m-Y_0 + \sum_{j=1}^{m-1}(X_j-Y_j).
$$

The end bits contribute variance $1/2$. Each interior difference is equally likely to be $+1$ or $-1$ when it is nonzero, which happens with probability $1/4$. Different meetings are independent. The variance of the error is $(m+1)/4$.

On the penny clock, even if you know everything that happened before a meeting, the next closing toss has chance $1/2$ of matching the appointed penny. So the decisions to read again are independent fair bits on *both* clocks.

Suppose you got to see every one of those decisions, and nothing else. How long would you have to watch?

## Put a pencil mark on a toss

Write the closing bit $X_j$ on a scrap of paper. Under each penny keep another scrap bearing the *opposite* of its face. Call the two scraps $a$ and $b$. Give them different pencil marks even when the numbers on them agree.

Here is a way to run the penny clock. Toss a fair coin to choose one of the drawings. Send the top scrap out as the opening bit. Keep the lower one under the penny, setting the penny to the opposite of the number you keep.

| Drawing | Send out | Keep |
|---|---|---|
| Straight | $a$ | $b$ |
| Exchange | $b$ | $a$ |

Why does this work? If the closing toss disagrees with the penny, the two scraps bear equal numbers. Either drawing repeats the reading and leaves the face alone. We can toss for a drawing even where Alice needed no toss. If the closing toss agrees with the penny, the numbers differ. Choosing the drawing gives a fresh fair opening bit and leaves its opposite underneath, so the penny shows the opening bit. The pencil marks are for us. For the free clock, supply a fresh fair scrap $b$ at every meeting and discard the lower output.

**How long can they agree?** Take $m$ consecutive slips. Their values use the opening bit at the left end, both bits at each of the $m-1$ interior meetings, and the closing bit at the right end.

At the left end, two independent fair bits went into a randomly chosen permutation. The opening bit and the bit left under the penny are still independent and fair. So the opening bit is independent of the entire row that Alice takes away. The same argument keeps the row independently fair at every meeting.

If $m-1\le d$, every interior meeting uses a different penny. Each has a fresh independent bit waiting for it, just as on the free clock. The final closing toss is fresh too. Hence *every ordered word of length at most $d+1$ has exactly the same probability on the two clocks*.

One more minute suffices to spoil the agreement. On the free clock the chance of $m$ zeros is

$$
  \frac12\left(\frac18\right)^{m-1}\frac12 .
$$

Open high, then close low and open high at every interior meeting, then close low. Each interior pair costs three fair choices. At $m=d+1$ this is also the chance on the penny clock. At $m=d+2$ the penny clock gives zero chance.

If Dido names the length of the trial first, Alice knows how much change to bring.

## The post loses half the letters

Dido goes away. Start a new game. Alice keeps the appointments and posts the slips, one to a letter. Each letter has an independent chance $1/2$ of reaching Dido. The post knows nothing about the clock. Dido gets the survivors in order, with no dates, delivery times or indication of gaps.

Take three successive arrivals. Put a mark on the middle letter if its two neighbours both read zero. The middle letter may say anything at all.

~~~text
interval        1      2      3      4      5
post          kept   lost   kept   lost   kept
Dido sees       ?            any            ?
~~~

Put the dates back on for a moment. In the picture the outside letters are four minutes apart. Suppose the outside counts are $C_i$ and $C_{i+k+1}$, so that $k\ge1$ slips came between them at Alice's end. Two zeros require

$$
     Y_{i-1}=1,\qquad X_i=0,\qquad Y_{i+k}=1,\qquad X_{i+k+1}=0.
$$

On the free clock these four bits are independent. Dido marks one letter in sixteen on average.

On the penny clock, toss in advance for all the drawings on the preceding page. Follow the pencil marks. No scrap goes out twice and a closing scrap can only go out at its own meeting or later. Of the four places above, only $X_i$ and $Y_{i+k}$ can hold the very same scrap. If they do, we have asked it to say both zero and one. Otherwise four different fair bits still give chance $1/16$.

For the two places to share a scrap, $X_i$ must first go under a penny. That penny next comes up for consultation $d$ meetings later. To come out at its $n$th subsequent consultation, the scrap must wait through $n-1$ decisions to leave it alone and then be exchanged. Thus

$$
 \Pr(X_i\text{ goes out as }Y_{i+k})=
 \begin{cases}
  2^{-(n+1)} & k=nd,\quad n=1,2,\ldots,\\
  0 & \text{otherwise}.
 \end{cases}
$$

In the picture, $k=3$. Give Alice three pennies. With probability $1/4$ she exchanges scraps at meeting 1 and again at meeting 4, taking back the scrap she put away. Before either outside letter is opened, the chance of a mark for this delivery pattern is $(3/4)(1/16)=3/64$.

Deliver all the letters and the outside pair of a triple always has $k=1$. Give Alice as few as two pennies and the test loses its effect entirely.

> How often does the post put the right two letters together?

## How many pennies?

Given the first delivery, just one of the next $k$ letters must arrive and the one after those must arrive too. There are $k$ places for the middle letter. Thus the chance of gap $k$ is $k/2^{k+1}$. For $z=2^{-(d+1)}$, the chance that the post has selected the same scrap twice is

$$
 \sum_{n=1}^{\infty}\frac{nd}{2^{nd+1}}\frac1{2^{n+1}}
 =\frac d4\sum_{n=1}^{\infty}n z^n
 =\frac{d z}{4(1-z)^2}.
$$

Only in that case must we strike out the chance $1/16$. The fraction of middle letters Dido can expect to mark is therefore

$$
              P_d=\frac1{16}\left(1-\frac{d z}{4(1-z)^2}\right).
$$

| Alice’s purse | One penny | Two | Three | Free clock |
|---|---:|---:|---:|---:|
| Marked fraction | $1/18$ | $45/784$ | $71/1200$ | $1/16$ |

Adding a penny halves $z$. The factor $dz$ cannot increase and the denominator $(1-z)^2$ strictly increases. Thus $P_d$ increases strictly to $1/16$. Every finite purse has its own answer.

**One mailbag will do.** Dido slides her window one letter at a time, keeping the last two counts and two tallies. Triples overlap. How much can the first mark tell her about a much later one?

On paper, just after Alice posts the last letter of the first triple, start a second row with independent fair scraps. Consult the rows in step, using the same future closing bits, choices of drawing and postal decisions. Each exchange removes one possible difference.

Suppose $r\ge1$ letters arrive strictly between the triples. Allow the last of these meetings for the opening reading needed by the later triple. In the preceding $r-1$ meetings each penny has at least $\lfloor(r-1)/d\rfloor$ chances to exchange. The chance of any surviving difference is at most $d\,2^{-\lfloor(r-1)/d\rfloor}$.

The second row scores the later triple independently of the first, with chance $P_d$ of a mark. Its score can differ from the original only if a difference survived. So the same summable bound controls the absolute covariance. On the free clock one intervening letter gives independence. Summing by separation gives variance $O(1/N)$ for the fraction marked among $N$ triples.

At $N=2^m$ guess free if the fraction is at least $1/16-N^{-1/4}$. Otherwise name the nearest $P_d$, breaking ties downwards. By Chebyshev's inequality the chance the fraction misses its mean by at least $N^{-1/4}$ is $O(2^{-m/2})$. The expected number of such misses is finite. Each finite purse has a positive gap to its nearest rival. Almost surely the guesses eventually stay right.

No finite mailbag certifies the answer. The post could deliver alternate letters. Alice can make any prescribed count at each selected minute by repeating her readings at both ends.

> If you live somewhere with a reliable post, you can do the losing yourself. You'll need a penny.
