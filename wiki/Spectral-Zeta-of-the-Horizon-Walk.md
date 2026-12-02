# Spectral Zeta of the Horizon Walk

The BlackOops alignment simulation (`test_alignment.py`) is, exactly, a measurement of a spectral zeta function of the walk graph. This page collects the exact results (all verified in `attack_spectral_zeta.py` and `attack_anisotropic_torus.py`, with data in `results_spectral_zeta.json` and `results_anisotropic_torus.json`).

## The eigentime identity

Let $P$ be the simple-random-walk transition matrix on a vertex-transitive graph with $N$ vertices, and $H = I - P$ its normalized Laplacian. The mean hitting time of a fixed target from a uniformly chosen *other* vertex is

$$\mathbb{E}[\tau] = \frac{N}{N-1}\,\zeta_H(1), \qquad \zeta_H(1) = \sum_{\lambda > 0} \frac{1}{\lambda},$$

the value at $s=1$ of the spectral zeta function with the zero mode removed. Equivalently: evaluate the trace of the zero-mode-reduced resolvent, $\sum_{\lambda>0} m_\lambda/(z+\lambda)$, at $z=0$ — the partial-fraction expansion of the resolvent *is* the mean alignment time, up to $N/(N-1)$.

## Exact table

| Graph | $\mathbb{E}[\tau]$ | Notes |
|---|---|---|
| Ring $\mathbb{Z}_N$ | $\dfrac{N(N+1)}{6}$ exactly | from $\sum_{j=1}^{N-1}\csc^2(\pi j/N) = (N^2-1)/3$; the repo's $N^2/2$ benchmark overstates by a factor $\to 3$ |
| Periodic grid $\mathbb{Z}_L^2$, $N=L^2$ | $\dfrac{N}{\pi}\bigl(\ln N + C\bigr)$, $C \to 0.613$ | exact spectral value at $N=1024$: $2461.34$ |
| Hypercube $Q_n$, $N=2^n$ | $N\bigl(1 + O(1/n)\bigr)$ | $1.079\,N$ at $n=16$ |
| Anisotropic torus $\mathbb{Z}_a \times \mathbb{Z}_b$ | $\dfrac{N}{N-1}\left[\dfrac{b^2-1}{3} + 2b\displaystyle\sum_{j=1}^{a-1}\frac{\coth(b x_j/2)}{\sinh x_j}\right]$, $x_j = 2\,\mathrm{asinh}\,\sin\frac{\pi j}{a}$ | single sum, exact; matches rational solves ($520/29$ on $\mathbb{Z}_3\times\mathbb{Z}_5$) and Monte Carlo |
| $\mathbb{Z}_a \times \mathbb{Z}_{a^3}$, $N=a^4$ | $\to \dfrac{N^{3/2}}{3}$ | a Cayley graph reaching the evaporation exponent |
| 3D torus $\mathbb{Z}_L^3$, $V=L^3$ | $\to G\,V$, $G = 1.516386059151978\ldots$ (Watson's constant) | a walk over $V \sim N^{3/2}$ cells gives $N^{3/2}$ with no tuned shape |

## The Gray code constraint does not select the ring

A step of the encoder walk flips one bit, but many graphs admit such a labeling:

- **Grid**: $\mathrm{label}(x,y) = \mathrm{gray}(x) \,\|\, \mathrm{gray}(y)$ — every edge has Hamming distance exactly 1 (verified exhaustively for $L = 2 \ldots 256$).
- **Block-split Gray codes** with split $n_1 + n_2$ are *exactly* the tori $\mathbb{Z}_{2^{n_1}} \times \mathbb{Z}_{2^{n_2}}$ (a 4-regular spanning subgraph of the $n$-cube). The $3:1$ split ($n = 4m$, blocks $3m + m$) gives $H = N^{3/2}/3 \cdot (1 + O(\log N / \sqrt N))$.

So Open Question 2's hoped-for derivation of the $\sqrt{N}$ overhead from "the" Gray code graph is underdetermined: every exponent in $[1,2]$ is reachable by the block split / aspect ratio, and the prefactor is free ($b = c\,N^{3/4}$ gives $H/N^{3/2} \to c^2/3$). What is *not* reachable with bit-flip Cayley graphs of $(\mathbb{Z}_2)^n$ alone: with generating set $S$, $N/2 \le H \le N|S|/2 = O(N \log N)$ — the $\sqrt{N}$ overhead needs the cyclic Gray order, not group bit flips.

## The area pole

For the intrinsic scalar Laplacian on a smooth closed 2D horizon section $\Sigma$, the Weyl expansion gives

$$\operatorname*{Res}_{s=1} \zeta_\Sigma(s) = \frac{A}{4\pi},$$

measured numerically by rescaling the lattice Laplacian to unit physical area: slope of $\sum 1/\lambda_{\rm phys}$ vs $\ln N$ is $0.07957776$ on the torus ($L \le 2048$) and $0.07957747$ on the round sphere ($l \le 2\times10^5$), bracketing $1/(4\pi) = 0.07957747$. The spectrum supplies the area; Bekenstein–Hawking converts it to bits:

$$b_{\rm BH} = \frac{\pi}{\ell_P^2 \ln 2}\,\operatorname*{Res}_{s=1} \zeta_\Sigma(s).$$

Keeping these roles explicit also resolves an ambiguity in `constants.py`: $N$ "encoder positions" carry $\log_2 N$ bits of position information, while $N$ independent binary patches have $2^N$ configurations. Which object the encoder tracks changes how the walk scales with entropy.

## The 208.4 constant

$t_{evap}/(N\,t_P) = C\sqrt{N}$ with $C = 640\,(\ln 2)^{3/2}/\sqrt{\pi} = 208.373856\ldots$ exactly — an identity of the Hawking prefactor $5120\pi$, the $1/(4\ln 2)$ nats-to-bits conversion, and Schwarzschild geometry ($\ell_P^2 = \hbar G/c^3$ makes it mass-independent). Equivalent form: $t_{evap}/t_P = 480\,V_s/\ell_P^3$ where $V_s = \frac{4\pi}{3}r_s^3$ is flat-space bookkeeping for $M^3$ (not the Schwarzschild interior volume, which is not well defined).

## Consequences for the headline claims

1. Ring alignment ($N^2$) is slower than evaporation ($N^{3/2}$); grid alignment ($N\ln N$) is **faster** ($10^{-37}$ for a solar-mass BH). "Information can't reach the singularity before evaporation" holds on the ring only.
2. The wiki's reading of $N^{1.5}$ as "diffusive release across the 2D horizon" is backwards: isotropic 2D diffusion gives $N \ln N$ (resistance $R \sim \log N$). $N^{1.5}$ requires a quasi-1D conductor ($R \sim \sqrt{N}$), since on vertex-transitive graphs $H(u \to v) = 2N\,R(u,v)$.
3. Open Question 12 needs no GPU: hitting times on these graphs are exact sums evaluable in milliseconds at any $N$.

## See Also

- [[Bekenstein Bound]] — the bound the encoder saturates
- [[Random Walks on Cyclic Groups]] — the ring walk
- [[Cayley Graphs]] — graph structure of the encoders
- [[Open Questions and Future Work]] — Q1, Q2, Q4, Q12 status

## References

1. Aldous, D. & Fill, J. "Reversible Markov Chains and Random Walks on Graphs" (eigentime identity).
2. Watson, G. N. (1939). "Three triple integrals." *Quart. J. Math.* 10, 266.
3. Hawking, S. W. (1977). "Zeta function regularization of path integrals in curved spacetime." *Commun. Math. Phys.* 55, 133.
