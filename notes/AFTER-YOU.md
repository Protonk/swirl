# After you

> Can I leave you something to read while I go on with my calculation?

[Play together](https://protonk.github.io/swirl/after-you/) · [The opening game](../welcome/opening.md) · [The other experiments](README.md)

Put two positive integers side by side. Replace the smaller by the sum. The new number is what the slip says. If the entries agree, nothing happens. We can **join** two slips by adding the corresponding entries under the cover. Play on the result.

You start at `(3, 5)` and I start at `(5, 3)`. We can each make as many private additions as we please. We needn't take turns. Our only appointment is the join.

## The first answer

Suppose I might have started either way round. You take one step, writing eight. I haven't moved. Add our two columns and see what we can say to one another.

| Your slip | Mine | Joined | First replacement | Second replacement |
|---|---|---|---:|---:|
| (8, 5) | (3, 5) | (11, 10) | 21 | 32 |
| (8, 5) | (5, 3) | (13, 8) | 21 | 34 |

Your eight bought us a move either way. The first answer gives the same total. Subtract 21 from the second answer to recover the entry that survived the first addition. You can tell which slip I had.

There's a difficulty. I might have had the same good idea. Give me the second opening and let me write eight as well. We join at `(13, 13)`.

## Make some paper

Give me a slip showing `(1, 1)`. It can wait for me indefinitely. That's all an equal pair can do by itself.

* A dot `.` means make the ordinary addition.
* A plus `+` means spend a slip of ones. Join it to the working slip, then make the ordinary addition.

Each of these instructions finishes with one replacement. We offer our slips for a meeting only between finished instructions. I have to do some work after I add the ones. The join with the ones alone leaves the difference between my entries unchanged.

Try my first addition with a plus and yours with a dot. Continue separately with dots. Try to get the game to stick.

~~~text
yours     (3,5)    (8,5)    (8,13)    (21,13)    (21,34)    (55,34)
  gap         2        3         5          8         13         21
mine      (5,3)    (6,10)   (16,10)   (16,26)    (42,26)    (42,68)
  gap         2        4         6         10         16         26
~~~

My gaps after the mark fall between yours. We can each keep adding for as long as we please. To stop at the join our gaps must agree and point in opposite directions.

**Where did the ones come from?** We can make the paper by joining two working slips. Join `(3, 5)` and `(5, 3)`. That gives us `(8, 8)`. Take eight copies of the same opening and pool the columns to make each working slip. We're playing in units of eight. Every sum is eight times the one on this page. Divide readings by eight before using the examples. This version consumes eight opening slips per hand and two per mark. It assumes a stock of openings. Nothing in the rule lets us tear up a used slip and spend it again.

## Write to me

Here is a spelling we can agree on before parting.

| To write | Play |
|---|---|
| 0 | `..` |
| 1 | `.+.` |
| End of letter | `+.` |

Concatenate the instructions. After the end you may keep adding dots or start another letter. The reader will look for the first end. No two pluses touch and the last addition offered for a meeting is plain.

Play under separate covers. Each of us chooses a binary word and how much further to go before meeting. At contact, **add up your own two entries and keep that number**. Put both slips into the join. Listen for the first replacement. Each of us wins a reading by naming the other's word from our own total and this one public number. Both can win. Silence supplies no answer. We can lift the cover afterwards to inspect a stopped game.

I keep 173. You keep 60. We hear 233. What did each of us write?

<details>
<summary>Open the two slips</summary>

You wrote 0. I wrote 1 and made an extra addition.

~~~text
you   ..+.     (3,5) → (8,5) → (8,13) → (23,14) → (23,37)
me    .+.+..   (5,3) → (5,8) → (15,9) → (15,24) → (41,25) → (41,66) → (107,66)
~~~

The join gives `(130, 103)`. The smaller entry becomes 233. You subtract 60 to read my 173. I subtract 173 to read your 60. Here is how to read those totals.

</details>

## Find the marks

Write the Fibonacci numbers starting with $F_0=0$, $F_1=1$. Circle the largest one that fits in the total, subtract it and repeat on the remainder.

~~~text
60  = 55 + 5          = F10 + F5
173 = 144 + 21 + 8    = F12 + F8 + F6
~~~

Subtract six from the first index. That gives four additions for the first slip and six for the second. Lay out that many places. Start the weights three indices below the circled leader, then go down one index per place. Put a plus at each of the remaining circled numbers.

~~~text
 60    13   8   5   3                ..+.     0, end
        .   .   +   .

173    34  21  13   8   5   3        .+.+..   1, end, one further addition
        .   +   .   +   .   .
~~~

The reader never asks how long the other calculation ran.

### Why this works

Order a slip by size for a moment. An ordinary addition takes $(a,b)$ with $a<b$ to $(b,a+b)$. A plus first adds $(1,1)$. The smaller entry stays smaller during that preparation. Consequently we can follow the contribution of each slip of ones separately.

After $n$ plain additions from either opening the sorted entries are $F_{n+4},F_{n+5}$. A mark with $r$ additions since it was put down, **including its own**, has contributed $F_{r+1},F_{r+2}$. Both statements follow by adding successive entries. Thus the total $S$ and the absolute gap $D$ on an offered slip satisfy

$$
S=F_{n+6}+\sum_{r\in R} F_{r+3},\qquad
D=F_{n+3}+\sum_{r\in R} F_r,
$$

where $R$ contains the ages of the marks. With an ordinary last addition every age is at least two. No two ages are consecutive. The leading index in either sum is at least three beyond the largest remaining index.

Starting at index two, the greatest sum of nonconsecutive terms through $F_j$ is $F_{j+1}-1$. Take $F_j$ and the best sum through $F_{j-2}$, or skip it and use the best sum through $F_{j-1}$. The formula follows by induction from the empty sum and $F_2=1$. Hence no permitted terms below a leading term can impersonate it. Repeated subtraction recovers the whole spelling, including every dot.

**The gap carries the very same letter as the total.** With a single mark on the first addition, $D=F_{n+3}+F_n$ for $n\ge1$, strictly between $F_{n+3}$ and $F_{n+4}$. That proves the first wager even at the marked addition itself.

### When do we lose the next move?

Only equal gaps of opposite sign can cancel at the join. Under the spelling rule equal gaps force the same length and the very same marks by the argument above. In the opposite openings the larger entries start on different sides. Each addition exchanges the larger side. So identical instructions do stop the game.

**Two different letters always leave us a move.** The very first replacement is the sum of our totals. Each of us can now read the other. Two identical letters can also get through if one of us has gone further.

In two more private additions both entries will have changed. What stays put is the part of the spelling through the first end. For example, appending a second letter leaves the first one readable. There is no separate date or old pair stored on either slip.

## Take something away

Let a plus follow a plus. From `(3, 5)` try `+..` and `.++`. Both leave `(26, 16)`. The ages obey $F_3=F_2+F_1$, and the equality persists in both entries. Even a reader who lifts the cover can never recover the choice from that slip alone.

Let the last addition be marked. Now `+.` and `.+` give the same gap, six, since $F_1=F_2$. On opposite openings they join at `(25, 25)`. We needed the final dot to protect the next move.

Take away the paper instead. Offer me an unmarked calculation. Did you finish writing at eight and go on to thirteen, or finish at thirteen? Every entry agrees. The place where you meant to stop needs a physical difference somewhere.

## I know what I wrote

Take away my private total. Let me keep my letter, 0, and watch every later move of the joint slip. I forget how far I went after writing. Can I read your letter?

| My letter | Further dots | My slip | Your letter | Further dots | Your slip | Joined |
|---|---:|---|---|---:|---|---|
| 0 | 0 | (23, 37) | 11 | 1 | (278, 450) | (301, 487) |
| 0 | 2 | (60, 97) | 00 | 3 | (241, 390) | (301, 487) |

The first answer is 788. Every subsequent entry agrees too. My total was 60 or 157. That would have settled it immediately. Try both ways of getting 788 under **Try the join**.

**Make a receipt.** At contact, let each of my entries feed two more additions. Send $a+b$ to one end of a fresh slip and $b+a$ to the other. It reads $(S,S)$. I can come back for it whenever I please. The very rule that lets a meeting go silent keeps my receipt still.

We paid for two extra uses of each entry. If a slip can feed only one join, prepare two further working slips, one in each orientation. Apply my instructions to all three, spending three times the material and private work. Reversing a slip exchanges the sides on which we write and preserves every sum. So the two extras finish as mirror images. Join them to get the same receipt. This costs the ability to apply each choice three times before proceeding.

We supply the stock of slips, a way to align their columns, compare entries, add, choose where to spend a slip and bring two completed computations into contact. The integers grow without bound. There is no promise that a player will finish, consent to meet, or deliver a reply by a deadline. A player waiting for a reply cannot infer a jam from a long silence.

## Replay

~~~sh
python3 -m swirl
python3 -m swirl 01 101 --more 5 3
python3 -m swirl --read 60 233
python3 -m swirl 01 01 --more 2 2
python3 -m unittest -v tests.test_after_you
~~~

The [slips](../swirl/after_you.py) pass the current two integers on after each addition. The [reader](../swirl/dido.py) receives only the private total and the delivered sum. The [browser game](../figures/after-you/index.html) offers one to four digits, up to four extra dots in private and four more under each cover. The [printer](../swirl/letterpress.py) tabulates the reader’s answers for that range before play. Folding erases the draft. The [checks](../tests/test_after_you.py) try every pair of hands in that edition. The [three-clock experiment](UNIVERSE.md) remains available with `python3 -m swirl.universe`.

The two additions come from [Martingale §6a](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#6a-what-the-clock-keeps). The danger of joining two working machines comes from [Underhand §§12–15](https://github.com/Protonk/underhand/blob/c69eaa2eb7c180082600a93f8e328518caab34f1/paper/one-bit-is-all-you-need-and-you-aint-got-it.md). The rule about the smaller entry, the paper and the game of correspondence are proposals for Swirl.

**For the next player.** I know my own word. You may keep adding dots as long as you please. Can I trade my private total for a single penny if you let me hear two replacements?
