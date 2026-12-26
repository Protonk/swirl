# Reading room

All eleven PDFs are optional. GitHub and fresh checkouts contain the index and checksums. The links below point to source editions. Local copies go in `reading/cache/`. Reading 2 requires a supplied copy with the coda.

| Reading | PDF edition | Start here |
| --- | --- | --- |
| 0. One Bit Is All You Need, And You Ain't Got It | [Underhand, 34 pages](https://raw.githubusercontent.com/Protonk/underhand/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.pdf#page=32) | §§12–17 and [a third piece](../welcome/one-bit/README.md) |
| 1. Back Where? | [Supplied paper, 12 pages](https://raw.githubusercontent.com/Protonk/widdershins/a9358cefa6528a16d57ace0c478036afd3bcfde8/papers/back-where/back-where.pdf) | Sheets 6a–9, the tick and the subsequent acknowledgement |
| 2. It hath no bottom | Supplied dialogue with coda, 5 pages (`it-hath-no-bottom-coda.pdf`) | pp. 1–5, especially the two heads in the coda |
| 3. Landfall | [Committed book, 99 pages](https://raw.githubusercontent.com/Protonk/landfall/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf) | Introduction p. 3, papers beginning pp. 6, 51 and 62 |
| 4. Tilings of space and superhomogeneous point processes | [arXiv:0711.3963v1](https://arxiv.org/pdf/0711.3963v1) | §§I–III, especially the tile expansion |
| 5. The Disordered Heterogeneous Universe | [arXiv:2207.00519v4](https://arxiv.org/pdf/2207.00519v4) | §§III, IV.A–D, Figs. 3–4 |
| 6. Hyperuniformity of random measures on Euclidean and hyperbolic spaces | [Published version, 2026](https://link.springer.com/content/pdf/10.1007/s00208-026-03349-0.pdf) | §§1.3–1.5, Theorem 1.4 and Definition 1.6 |
| 7. Interaction ruling animal collective behavior depends on topological rather than metric distance | [Ballerini et al., arXiv:0709.1916v1](https://arxiv.org/pdf/0709.1916v1) | Results, Figs. 2–3 and border correction |
| 8. Limited interactions in flocks | [Bode, Franks & Wood, journal PDF](https://europepmc.org/api/getPdf?pmcid=PMC3033030) | §2, Table 1 and Figs. 1–2 |
| 9. Modelling collective motion in animals and the impact of underlying social networks | [Bode, York PhD thesis](https://etheses.whiterose.ac.uk/id/eprint/1609/1/thesis_Nikolai_final_submission.pdf#page=74) | Chapter 3, especially §3.5, pp. 83–87 |
| 10. Bose-Einstein Condensate general relativistic stars | [Chavanis & Harko, arXiv:1108.3986v1](https://arxiv.org/pdf/1108.3986v1#page=12) | §VI.C, equations (84)–(90), Figs. 7 and 9 |

To fetch the ten editions with URLs and check them again offline, run these commands from the project root.

~~~sh
python3 reading/fetch.py --available
python3 reading/fetch.py --available --check
~~~

`--available` always selects those same ten, even if the coda is present. A failed download or a wrong digest fails the run. The desk leaves mismatched files in place. To replace them, save any editions you want to keep first, then add `--replace` to a fetch command. The desk verifies each incoming copy before replacing its cached file.

Git tracks the [SHA-256 manifest](SHA256SUMS) for the eleven PDFs listed above. From the project root, verify the copies offline with

~~~sh
python3 reading/fetch.py --check
~~~

To populate an empty cache, supply the directory holding the original coda PDF under the name in the manifest. The command also accepts local copies of the other files and fetches missing ones from the pinned URLs. The coda is the one edition for which this index has only a supplied copy. A second machine can use the existing cache directory as its input and populate the entire cache offline.

~~~sh
python3 reading/fetch.py --from-dir /path/to/source-pdfs
~~~

## 0. One Bit Is All You Need, And You Ain't Got It

[Underhand at the pinned revision](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.pdf) · [Lean companion](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/README.md) · [Small experiments](https://github.com/Protonk/underhand/tree/759f9e7249f5939256ad402184c5162cc69c0523/forays)

Swirl uses Underhand at [`759f9e7`](https://github.com/Protonk/underhand/commit/759f9e7249f5939256ad402184c5162cc69c0523) for both the manuscript and the Lean example. If you have an earlier edition, move `reading/cache/one-bit.pdf` aside and run `python3 reading/fetch.py` from the root.

The vacancy in §12 goes round twice while each guest goes round once. In §15 the occupation records on two rings can agree for ever while the joined rings disagree about the possibility of a move. In §17 a single office can recover the whole street by keeping each count of returns.

**Swirl check.** Join three pieces at once. Give Dido a tick on every change and a bell at one switch. [What can she learn before the first bell?](../welcome/one-bit/README.md)

## 1. Back Where?

Adam Hyland. The handoff copy agrees byte for byte with the Widdershins PDF at revision a9358cefa6528a16d57ace0c478036afd3bcfde8. Sheets 1–5 successively distinguish hearing a return, bringing home a latch, finishing a payment, and choosing a reference for a glued dial. A payment can cross home before its acknowledgement. At the tick on the four in sheets 6a–6b the hand is at zero, but there are four possible places where the traveller has reached on the rim. The following away report excludes an exact landing. The surviving centre readings $h=7,8,9$ give starting marks $-h\bmod12=5,4,3$. Sheet 8a changes the choice of free label around the same triangle. Sheet 9 changes the circuits a player can actually perform. [Pinned source PDF](https://github.com/Protonk/widdershins/blob/a9358cefa6528a16d57ace0c478036afd3bcfde8/papers/back-where/back-where.pdf)

**Swirl check.** Enumerate the 12 marks, keep first-lap reports, and use 8, 2, 2 after a second-leg tick or 2, 2, 8 otherwise. All twelve two-lap records differ. Knowing the mark still leaves the two penny rules tied on fixed-row circuits. Which changes in an apparatus grant Dido a genuinely new question?

## 2. It hath no bottom

The supplied edition includes the fifth-page coda. The opening credits Adam Hyland's *Why i Is in Euler's Identity*. In the dialogue, composition of two equal half-journeys to $-1$ forces the halfway multiplier to square to $-1$. The penny supplies a lift of a phase $a$ to $Z=\sigma e^{i\pi a}$, with face $\sigma=\pm1$. A seam crossing changes the face and joins the two ends of the lift. Half a turn multiplies $Z$ by $i$. For harmonic payments, let $m,n$ be the payment indices at tick $j$ and tick $j+2$. The overshoot at a crossing payment $j$ is less than $1/j$. Thus $H_n-H_m\to2$ and integral comparison gives $\log(n/m)\to2$. The limiting ratio $e^2$ describes the payment clock of the returning face. Supplied edition, pp. 1–3 (`it-hath-no-bottom-coda.pdf`)

On p. 4, reversing the first packet before interleaving makes each exposed prefix an interval of the original periodic deck. Every even prefix balances the colours, so each aligned pair balances. Every prefix of length $4j$ balances the suits, so every aligned four contains all four suits. The pair products $A,B$ are each $\pm i$ and $AB=-1$, whence $A=B$. Two legal openings, hearts–spades–clubs–diamonds and hearts–clubs–spades–diamonds, have identical colour reports and opposite values of $A$. The independent fair orientations need the particular bottom-up procedure. At even remaining length its ends differ, a fresh fair choice decides the first removal, and the next colour is forced. Reading the deal in reverse preserves the independence of pair orientations. Gilbreath example and attribution, p. 4 (`it-hath-no-bottom-coda.pdf`)

**Swirl question.** In the coda, one halfway heads comes with hand 8 and the other with hand 2. Exchanging halves and flipping on departure from the second half is enough memory to complete the next step. Redrawing a phase can preserve the halfway odds while destroying certainty about the two-step outcome. How much of a hidden relation survives when a player keeps only the changes? Coda (`it-hath-no-bottom-coda.pdf`)

## 3. Landfall

Adam Hyland. The local book is the existing PDF object at commit 0ae637a90ae33828bc557e74b4085e2343cd1427, path *papers/book/LANDFALL.pdf*. Its introduction gives the two-step, 24-mark pencil game in [the first pass](../notes/FIRST-PASS.md#three-things-to-try-with-a-pencil). [Pinned book](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf)

- **There and Back Again.** With irrational logarithmic stride, a fixed rooted nondecreasing scale is forced to be logarithmic precisely when the checked departures are dense and every checked lifted move pays the saved first piece. A wrong scale can still be exact at all halving endpoints. The paper bends its scale downward in §10.3. Swirl computes the upward piecewise linear example in notebook B. [Pinned paper, §§3 and 10](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md)
- **What a Return Remembers.** Join the $3/2$ walk just after a halving. From $x\ge4/3$ the next halving takes one move and lands at $3x/4$. From below $4/3$ it takes two and lands at $9x/8$. On the rescaled post-halving circle $u=\log_2(x)/\theta$ both branches advance by $2-1/\theta$ modulo one. A single tick of this new clock can hide an interior payment. [Pinned paper, §1](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/return-remembers/WHAT-A-RETURN-REMEMBERS.md)
- **Which Number Should Dido Send?** The twelve carry bits 0101 0110 1011 constrain the stride to $[7/12,3/5)$. The midpoint $71/120$ guarantees worst absolute error $1/120$ over that entire record. The mediant $10/17$ answers a different question about surviving either next splitting count. Swirl likewise specifies the loss before asking what to transmit. [Pinned paper, opening example](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/optimal-recovery/WHICH-NUMBER-SHOULD-DIDO-SEND.md)

## 4. Tilings and conserved moments

Andrea Gabrielli, Michael Joyce and Salvatore Torquato. *Tilings of space and superhomogeneous point processes*, arXiv:0711.3963v1 (2007). Partition Euclidean space into equal-volume tiles and replace the continuous mass of each tile by points with the same total mass. The constant term of the Fourier difference cancels tile by tile. Placing a point at the tile's centroid preserves the first moment as well, cancelling the linear term. With regular, short-range correlated moment fluctuations, a leading quadratic amplitude gives quartic small-$k$ power. Matching higher moments can raise the power further. Long-range correlations of the tile shapes or orientations can change the exponent. [Version 1, §§II–III](https://arxiv.org/abs/0711.3963v1)

**Swirl derivation.** A two-card tile always has one red, but moving it from left to right changes its first moment. The random orientation survives in the dipole. The sign spectrum in A begins at order $k^2$. The order follows from the actual constrained quantity and the orientation law.

## 5. A catalogue of galaxies

Oliver H. E. Philcox and Salvatore Torquato. *The Disordered Heterogeneous Universe: Galaxy Distribution and Clustering Across Length Scales*, arXiv:2207.00519v4 (2023). The principal catalogue uses halo centres as galaxy proxies at redshift zero, selected with at least 64 simulation particles per halo. Their comparison uses 1,000 high-resolution Quijote realizations with varying initial conditions, periodic boxes of side $1000\,h^{-1}\mathrm{Mpc}$, roughly $10^5$ tracers per box, and matched-density Poisson catalogues. They estimate pair correlations and the structure factor. Figure 4 obtains sphere-count variance from the pair correlation. Its dashed curves extend the measurement using an assumed large-scale spectrum. The reported correlation tail appears at separations of order $200\,h^{-1}\mathrm{Mpc}$ and above. The asymptotic $k^{0.96}$ law comes from the cosmological model. A finite box has fundamental wavenumber $2\pi/L_{\rm box}$. [Version 4, §§III–IV and Figs. 3–4](https://arxiv.org/html/2207.00519v4)

**Swirl control.** Suppose a catalogue independently keeps each of $N$ objects with probability $q$. Conditioning on $N$ gives $\operatorname{Var}N_{\rm kept}=q^2\operatorname{Var}N+q(1-q)\mathbb EN$. Even when mass fluctuations are suppressed, sampling can add a term proportional to volume. The formula is a thinning example. Actual halo selection depends on mass and environment. Which field, catalogue and sampling rule would the inhabitants have access to?

## 6. Hyperbolic random measures

Michael Björklund and Mattias Byléhn. *Hyperuniformity of random measures on Euclidean and hyperbolic spaces*, **Mathematische Annalen** 394, article 46 (2026). We use the published numbering. In §1.3 the Euclidean ball-variance test has an equivalent small-frequency diffraction test. In real hyperbolic space, large balls have boundary area comparable with their volume. [Published paper, §§1.3–1.5](https://doi.org/10.1007/s00208-026-03349-0) · [2024 preprint](https://arxiv.org/abs/2405.12737v1)

**Theorem 1.4 as stated.** Let $\mu$ be the law of an orientation-preserving-isometry-invariant, locally square-integrable random measure on $\mathbb H^n$ ($n\ge2$). Local square integrability means finite second mass moments on bounded sets. Section 2.2 adopts ergodicity as a standing convention. Write $V_R$ for metric-ball volume, $NV(R)$ for its mass variance, $b=(n-1)/2$, and $\eta_c$ for centred complementary diffraction in the real parameter $u$ corresponding to $iu$. The conclusions are

$$
\limsup_{R\to\infty}NV(R)/V_R>0.
$$

If $\eta_c(\{0\})>0$, then $\liminf NV(R)/(R^2V_R)>0$. If $\eta_c([\delta b,b])>0$ for some $0<\delta<1$, then $\liminf NV(R)/V_R^{1+\delta}>0$. Both lower limits are as $R\to\infty$. The first conclusion gives a subsequence of radii. Definition 1.6 instead requires $\eta_c=0$ and principal diffraction $\eta_p((0,\varepsilon])=o(\varepsilon^3)$. The power three is the local Poisson spectral scale. This criterion can distinguish processes even when ball counts retain volume-order fluctuations. [Published theorem, p. 7, and definition, p. 8](https://link.springer.com/content/pdf/10.1007/s00208-026-03349-0.pdf#page=7)

**Swirl scope check.** The strict lower bound concerns genuine fluctuations. A deterministic multiple of hyperbolic volume has identically zero centred diffraction and zero variance on every disk, even with positive intensity. The printed statement uses the general term “random measure”. The strict positivity step in §8 needs spectral mass. Our disk-count control uses a positive-intensity Poisson process, for which the variance can be computed directly. What additional observations would measure a spectrum, given only two echoes and a set of nested rings?

## 7. Spatial anisotropy in wild starlings

M. Ballerini and colleagues, *Interaction ruling animal collective behavior depends on topological rather than metric distance: Evidence from a field study*, PNAS 105 (2008), 1232–1237. The cache holds the September 2007 arXiv v1 preprint. Stereo photographs of ten Rome flocking events gave 3D positions. At rank $n$, average the outer products of unit bearings to the $n$th neighbour across reference birds, correcting for the flock border. The eigenvector of the smallest eigenvalue points along the least crowded direction. Its squared projection on the unit flock velocity, averaged over frames, gives $\gamma(n)$. Isotropy gives a reference value of $1/3$. The authors fitted the declining part of the curve to find its crossing of that level. Across densities the fitted rank averaged $6.5\pm0.9$ (s.e.), while its distance in metres grew with flock sparseness. [Preprint, Results and Fig. 3](https://arxiv.org/abs/0709.1916v1) · [Journal edition](https://doi.org/10.1073/pnas.0711437105)

**Interpretation.** The authors infer an interaction range organized by neighbour rank and discuss limited visual tracking. Their separate perturbation simulations address cohesion. The photographs give spatial bearings. Identifying whom a particular bird consulted requires further evidence. Swirl's seven-eligible-neighbour control is our design.

## 8. An apparent range from sampling one partner

Nikolai W. F. Bode, Daniel W. Franks and A. Jamie Wood, *Limited interactions in flocks: relating model simulations to empirical data*, J. R. Soc. Interface 8 (2011), 301–304. The cache holds the four-page journal edition, published online in 2010. A uniformly selected focal bird draws one partner from its visible metric neighbourhood, with weight inversely proportional to distance. Repeated draws accumulate local responses. The authors interpret the combined displacement between observations. They explicitly deny a direct physical interpretation to any particular elementary update. Across their simulations, the same anisotropy fit gave mean range $8.81\pm0.749$ (s.e.m., Fig. 2). They recovered the qualitative rank and density pattern using a mechanism that admits every visible neighbour in range. [Journal article, §2 and Figs. 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3033030/)

**Swirl question.** Could a signed displacement distinguish mechanisms that agree about the decline in spatial anisotropy? The nine-bird release measures that response directly.

## 9. The update and the camera

Nikolai W. F. Bode, *Modelling collective motion in animals and the impact of underlying social networks*, University of York PhD thesis (July 2011). In chapter 3, §3.5, eq. (3.2) specifies the partner lottery. Eqs. (3.3–3.5) give the desired repulsion, alignment and attraction velocities. The capped rotation comes before the position update in eq. (3.6). Only the focal bird advances. A step lasting $\Delta t$ comprises $N$ draws with replacement. Recording every $T=1$ second at $\Delta t=0.025$ seconds leaves 40 updates **on average** per individual between frames. The published comparison used 1,000 individuals and the final 90 seconds of 1,100-second runs. The appendix describes the convex-hull border treatment and how the breakpoint of the anisotropy fit was chosen. [Archived thesis, chapter 3](https://etheses.whiterose.ac.uk/id/eprint/1609/1/thesis_Nikolai_final_submission.pdf#page=74)

**Swirl derivation.** The permitted turn is $120^\circ\times0.025=3^\circ$, enough to copy Alice's entire imposed $2^\circ$ signal in one alignment. A frame labelled “one step” can contain several updates of Dido or none.

## 10. Two stars

Pierre-Henri Chavanis and Tiberiu Harko, *Bose-Einstein Condensate general relativistic stars*, [arXiv:1108.3986v1](https://arxiv.org/pdf/1108.3986v1#page=12). Use the relativistic equation of state (84). The series of static solutions continues past the first mass peak at $\sigma=K\rho_c/c^2\simeq0.398$. The authors assign radial instability to that branch. See (89), Figs. 7 and 9, and the discussion following (95). For the growing solution when a squared radial frequency is negative, see [Kokkotas and Ruoff, §2](https://www.aanda.org/articles/aa/pdf/2001/05/aa10245.pdf#page=3).

**Swirl calculation.** Give Dido only the radius and the static vacuum metric outside the star. Equation (54) makes this a measurement of radius and mass. Can two equilibria give the same readings? Let Alice choose different material constants $K=2\pi a\hbar^2/m^3$ for the two interiors.

Run `python3 -m swirl.condensate`. In units $R_*=\sqrt{K/(2\pi G)}$ and $M_*=c^2R_*/G$ from (61)–(64), write $x=r/R_*$ and $z=M(r)/M_*$. Put $y=K\rho/c^2$ and $q=KP/c^4$. Equation (84) gives $y=w+3w^2$ and $q=w^2$ for $w\ge0$. Use enthalpy $h=\int_0^q dq/(y+q)=\tfrac12\log(1+4w)$. Hydrostatic balance and mass continuity (50)–(51) become

$$
\frac{dz}{dx}=2x^2 y,\qquad
\frac{dh}{dx}=-\frac{z+2x^3q}{x(x-2z)}.
$$

Start with $y(0)=\sigma$. The leading central terms are $z=2\sigma x^3/3$ and $h=h(0)-(\sigma/3+q(0))x^2$. Integrate to the first zero of $h$. Bisect in $[0.30,0.31]$ and $[17,18]$ for surface compactness $z/x=0.15$. Radial steps 0.001 and 0.0005 give the following rounded values.

| Interior | $\sigma$ | $R/R_*$ | $M/M_*$ | Radial stability from the paper |
|---|---:|---:|---:|---|
| A | 0.300808 | 2.035384 | 0.305308 | Stable |
| B | 17.0365 | 1.227625 | 0.184144 | Unstable |

Choose $K_B/K_A=(x_A/x_B)^2\simeq2.748912$ to match radii. Equal compactness then matches the masses to numerical precision. The [integrator](../swirl/condensate.py) computes static profiles only. The [checks](../tests/test_counterfactuals.py) include both brackets and the paper's first peak. These are model equilibria. The [three-minute game](../papers/three-minutes-exactly/three-minutes-exactly.md) takes only the doubling of a growing contribution from the stellar example.
