# Which zero did you add?

16 December 2026

Give Alice the complex number `CMPLX(-1.0, -0.0)`. She may add zero. Give Dido the result. She can compare it with the original and take its principal square root. We use C's Annex G rules and round to nearest.

| Alice's move | Dido receives (real, imaginary) | Equal under C `==` | Square root |
| --- | --- | --- | --- |
| Leave it alone | (−1, −0) | Yes | −i |
| Add real +0 | (−1, −0) | Yes | −i |
| Add complex (+0, +0) | (−1, +0) | Yes | +i |
| Add complex (+0, −0) | (−1, −0) | Yes | −i |

Adding a real touches only the real part. Adding a complex number makes the two imaginary parts meet. Opposite zeros sum to +0. The square root reads the sign as the side of the cut along the negative real axis. All four results are exact. See the C23 draft on [branch cuts, §7.3.3](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf#page=210) and [addition, G.5.3](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf#page=557), and [IEEE 754-2019, §6.3](https://doi.org/10.1109/IEEESTD.2019.8766229).

Which later calculations let Dido substitute values that compare equal? Kahan follows the sign through [*Branch Cuts for Complex Elementary Functions*](https://homes.cs.washington.edu/`ztatlock/599z-17sp/papers/branch-cuts-kahan-87.pdf#page=2).

## What does the sign remember?

Start again with (+∞, +2) and (+∞, −2). C's `cproj` sends them to (+∞, +0) and (+∞, −0). They compare equal. Negate each and ask `carg` for its angle. The answers are −π and +π. One direction, two readings a turn apart. Take the sine of half the angle and get −1 and +1. Insert a complex (+0, +0) addition just after projection and both give −1.

Here the sign identifies which of the two promised inputs Alice supplied. [N3536](https://www.open-std.org/JTC1/SC22/WG14/www/docs/n3536.pdf) removes the Riemann sphere from the description of `cproj`. [The C2y draft, §7.3.9.5](https://www.open-std.org/JTC1/SC22/WG14/www/docs/n3886.pdf#page=237) spells out the copy of the sign.

Change the rules. Allow Alice to write either signed zero directly. The bit still tells Dido which root to take. It no longer certifies how the sign came to be there.

## Why “pole” was troublesome

[Adam's question](https://langdev.stackexchange.com/questions/3508/what-programming-languages-contain-a-built-in-imaginary-data-type) asked which languages could leave the real component of $3i$ absent. Multiplying by $\infty+2i$ can expose the extra zero through $0\times\infty$. Jim Thomas and Jerome Coonen had given the same example with 2 and 3 exchanged in [N3215](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3215.pdf).

In a separate discussion [Thomas asked which function the library specifies](https://mailman.oakapple.net/pipermail/cfp-interest/2024-February/003010.html). [Coonen challenged “simple pole” in IEEE 754 §9.2 and proposed renaming C's error](https://mailman.oakapple.net/pipermail/cfp-interest/2024-March/003030.html). [N3324](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3324.pdf) kept the name. Its example `log(0)` reports a pole error. In complex analysis zero is a [logarithmic branch point](https://dlmf.nist.gov/4.2#i). The proposal's description of it as an essential singularity is mistaken.

Gamma has [simple poles](https://dlmf.nist.gov/5.2#i) at zero and −1. In [C Annex F.10.5.4](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf#page=545), `tgamma` takes signed zeros to correspondingly signed infinities. At −1 it returns NaN. Try `tgamma(x-1)` and `tgamma(x)/(x-1)`. The [recurrence](https://dlmf.nist.gov/5.5.E1) relates the expressions away from the poles. For either signed zero, subtraction first loses the sign at −1. Calling `tgamma` first gives opposite infinities after division. For $x=\pm 2^{-55}$, binary64 subtraction **rounds** both arguments to −1. The second route still gives opposite finite results.

## Replay

Run [replay.c](replay.c) from the repository root with signed zeros enabled.

~~~sh
out=$(mktemp -d)
cc -std=c17 -O2 reports/signed-zero-01/replay.c -lm -o "$out/zero"
"$out/zero"
~~~

Observed on arm64 macOS 26.7.1 with Apple Clang 21, both `-O0 -fno-builtin` and `-O2`. The program selects round-to-nearest. `CMPLX` supplies the components directly.

## The reader's next deal

Alice may start at (−1, +0) or (−1, −0). Dido must replace the addition of real +0 by addition of one fixed complex zero. Can she preserve both square roots if the rounding mode is chosen after she commits, either nearest or toward negative infinity?

<details>
<summary>What a fresh Astra reader found, and a change of rule</summary>

The reader predicted failure and checked all 16 combinations of starting side, complex zero and mode in both builds. Equal signs survive addition. Opposite signs yield +0 under nearest and −0 under downward rounding. So Dido needs an imaginary −0 under nearest and +0 under downward rounding.

The reader suggested probing the mode with one addition. Let Dido commit to **an expression**. Add +0 and −0 at run time, negate the result and use it as the imaginary component. This supplies exactly the zero she needs if the mode holds through both additions. Run `"$out/zero" deal` to check.

The sign she has just manufactured lets her preserve the sign she was given. Which starting side can she lose if the mode changes between those two additions?

On a second reading Astra found a way around the appointment. Give Dido access to the incoming sign before she chooses her zero. She can copy it with `CMPLX(0.0, cimag(z))`. Equal signs survive either mode. Who had to see what, and when?

</details>
