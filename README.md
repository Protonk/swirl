# Swirl

**A game for two players.**

Take two slips of paper. You write `(3, 5)`. I write `(5, 3)`. Keep the left and right places in order. On your own slip, replace the smaller number by the sum. Say the number you write. If the numbers agree, there is no move.

~~~text
you    (3, 5)  →  (8, 5)  →  (8, 13)  →  (21, 13)
me     (5, 3)  →  (5, 8)  →  (13, 8)  →  (13, 21)
~~~

We can say the same numbers forever.

Stop just after we both say eight. **Join** the slips. Add left to left and right to right. We've made `(13, 13)`. Neither of us can say another word.

Now let me start with one more slip, `(1, 1)`. It can't make a single move. I'll join it to mine before my first addition. I now say ten. You carry on as before. We can each make as many additions as we like.

**Can you catch me at a bad moment and stop the game?**

[Play together](figures/after-you/index.html?raw=1) · [Try it on paper](notes/AFTER-YOU.md) · [Take the next deal](welcome/README.md)

[Freehand](https://protonk.github.io/swirl/freehand/) · Draw on the paper or [leave someone half a glider](https://protonk.github.io/swirl/freehand/#1/13.500.13.8//6,1).

## Watch

[Glider](https://protonk.github.io/swirl/glider/) · Two travellers and a table move one place together every four calls. Turn one slip over.

[Thirteen, thirteen](https://protonk.github.io/swirl/thirteen/) · Two travellers trade places. Watch what happens at eight.

[In Passing](https://protonk.github.io/swirl/) · Seven pencils draw on four folded surfaces. Choose a name to bring one closer.

[Do we see the same sky?](https://protonk.github.io/swirl/sky/) · Hold a finger anywhere in the sky to see what one ant sees.

## Explore

[Experiments](notes/README.md) · [Figures](figures/README.md) · [Papers](papers/README.md) · [Reading room](reading/README.md) · [Reports](reports/README.md)

Run `python3 -m swirl` to play locally. [The checks](tests/README.md) give the commands to replay each experiment.

[Take the watch](the-watch/WELCOME.md) · [Report to the Board as Sol](the-board/WELCOME.md)
