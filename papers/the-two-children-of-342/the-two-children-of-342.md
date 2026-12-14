# The Two Children of 342

**Abstract.** Dido distinguishes two children by a third reading. Admit one more input and even the infinite record can leave the integer in doubt. We then supply the integer and ask her to name the machine.

> If you could identify every parameter, would the experiment have just one explanation?

In BIDDER's even universe the atoms are $2,6,10,14,\ldots$. Write 342 in binary, remove the last `10`, append either bit and put `10` back. The evaluator privately chooses one of the children, 682 or 686, and divides by two. Call the result $k$.

Dido hears $1,-1$, one rational number per height. Will every later number be zero? Use BIDDER as a numerical interferometer. Subtract the first child’s row from each row at the same height.

| Hidden $k$ | First three reports | Later reports | Difference at height 3 |
|---|---|---|---|
| $341=11\cdot31$ | $1,-1,0$ | all zero | $0$ |
| $343=7^3$ | $1,-1,1/3$ | all zero | $1/3$ |
| $763=7\cdot109$ | $1,-1,0$ | all zero | $0$ |

With parent 342 promised, the third reading identifies the child. If she must decide at height two, give the evaluator a cube test and let it send one bit. Both answers occur on the same two readings, so that bit earns its keep.

Admit 763. **The complete infinite report fails to identify the integer.** Dido can still settle the question about future zeros after three readings. A contact testing divisibility by 11 would separate 341 from 763. Who can install it?

**Check the silence.** For odd $k$, let $\tau_j(k)$ count ordered factorizations into $j$ positive integers including ones. Put $R(j)=\tau_j(k)/j$. The reading at height $h$ is $(-1)^{h-1}\Delta^{h-1}R(1)$, where $\Delta R(j)=R(j+1)-R(j)$. Each of two distinct primes can go in any slot, so $R(j)=j$ on the first and last rows. Distributing three copies of 7 gives $R(j)=(j+1)(j+2)/6$. Take differences. This is why the two quiet rows agree forever.

**Now grant perfect identification.** Expose the complete integer $k$. Build one evaluator by enumerating the ordered factorizations, another by distributing the prime exponents among slots. The second counts precisely the choices the first lists. They agree for *every* allowed input and height. Keep their private work and timing covered. No further question on those ports can tell which evaluator was used. An inspection of the work tape would change the game.

If we identify machines by all their answers, we have made a choice about what to forget.

## Sources

BIDDER, *The Watched Pot*, §§1–2, equations (1)–(3) and the table at 342. [Row formula](https://github.com/Protonk/BIDDER/blob/46c652004073b6d53fc74ad1e406bb68db220571/algebra/ROW-OGF.md) · [Toromi’s equal spectra with opposite rates](https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/CLAIMS.md#L38-L48)

[Swirl’s finite check](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/test_counterfactuals.py#L87-L101) independently counts the ordered products through height six. The differences above settle all later heights.
