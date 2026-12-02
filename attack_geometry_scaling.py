"""
ATTACK ON OPEN QUESTIONS 2, 4, 12
==================================
Q2:  Where does the N^{1.5} evaporation scaling sit relative to graph
     hitting times? (cycle Z_N vs hypercube Q_n)
Q4:  Scrambling time vs alignment time (Hayden-Preskill check)
Q12: Vectorized Monte Carlo pushed to larger N

BONUS CORRECTION: test_alignment.py uses "theoretical mean = N^2/2" for
the return time on Z_N. The EXACT mean hitting time of vertex 0 from a
uniform random start on the cycle is N(N+1)/6 ~ N^2/6, since
E[T] = k(N-k) from vertex k, averaged uniformly:
    (1/(N-1)) sum_{k=1}^{N-1} k(N-k) = N(N+1)/6.
Equivalently E[tau] = N/(N-1) * zeta_H(1) with zeta_H(1) = (N^2-1)/6
(see attack_spectral_zeta.py). We verify this.
(An earlier revision of this file used (N^2+3N-1)/6; that was an
arithmetic error, corrected here.)

All random walks vectorized over walkers (batch step) for speed.
"""

import numpy as np
import time
import json

rng = np.random.default_rng(20261202)
OUT = {}


# ---------------------------------------------------------------------
# PART A (Q12 + correction): vectorized hitting time on the cycle Z_N
# ---------------------------------------------------------------------
def hitting_time_cycle(N, n_walkers=4096, max_steps=None):
    """Mean steps to hit vertex 0 from uniform start, vectorized."""
    pos = rng.integers(1, N, size=n_walkers)  # uniform over nonzero vertices
    alive = np.ones(n_walkers, dtype=bool)
    hit_at = np.zeros(n_walkers, dtype=np.int64)
    step = 0
    while alive.any():
        step += 1
        move = rng.choice(np.array([-1, 1]), size=alive.sum())
        idx = np.where(alive)[0]
        pos[idx] = (pos[idx] + move) % N
        just_hit = alive & (pos == 0)
        hit_at[just_hit] = step
        alive &= ~just_hit
        if max_steps and step >= max_steps:
            break
    return hit_at[hit_at > 0]


print("=" * 72)
print("PART A (Q12): Vectorized cycle hitting times — exact formula check")
print("=" * 72)
print(f"{'N':>8} {'mean sim':>12} {'N^2/2 (repo)':>14} {'N(N+1)/6':>14} {'sim/exact':>10}", flush=True)
cycle_results = []
for N in [50, 100, 200, 500, 1000]:
    n_walkers = max(1024, min(16384, int(4e8 / N**2)))
    t0 = time.time()
    hits = hitting_time_cycle(N, n_walkers)
    mean_sim = hits.mean()
    exact = N * (N + 1) / 6
    print(f"{N:>8} {mean_sim:>12.1f} {N**2/2:>14.1f} {exact:>14.1f} {mean_sim/exact:>10.4f}  "
          f"({n_walkers} walkers, {time.time()-t0:.1f}s)", flush=True)
    cycle_results.append(dict(N=N, mean=mean_sim, exact=exact,
                              repo_theory=N**2 / 2, n_walkers=n_walkers))
OUT["cycle_hitting"] = cycle_results

Ns = np.array([r["N"] for r in cycle_results], float)
Ms = np.array([r["mean"] for r in cycle_results])
fit = np.polyfit(np.log10(Ns), np.log10(Ms), 1)
print(f"\n  Scaling fit: mean hitting time ~ N^{fit[0]:.3f}  (theory: 2.0)")
print(f"  -> Exact mean is N^2/6, NOT N^2/2: repo's Test ratio is off by 3x")
print(f"     (scaling exponent unaffected, but prefactor matters for the model)")
OUT["cycle_fit_exponent"] = fit[0]


# ---------------------------------------------------------------------
# PART B (Q2): hitting time on the hypercube Q_n  (Gray code graph!)
# ---------------------------------------------------------------------
def hitting_time_hypercube(n, n_walkers=2048):
    """Mean steps to hit the all-zeros vertex from uniform start on Q_n.
    By symmetry this depends only on Hamming weight; lumped chain."""
    N = 2**n
    # start uniform over nonzero vertices: weight w ~ Binomial(n, 1/2), w>=1
    w = rng.binomial(n, 0.5, size=n_walkers)
    w[w == 0] = rng.integers(1, n + 1, size=(w == 0).sum())
    alive = np.ones(n_walkers, dtype=bool)
    hit_at = np.zeros(n_walkers, dtype=np.int64)
    step = 0
    while alive.any():
        step += 1
        idx = np.where(alive)[0]
        bit = rng.integers(0, n, size=idx.size)
        # flipping a random bit: weight -> w+1 if bit was 0, w-1 if bit was 1
        # P(bit set) = w/n
        decrement = rng.random(idx.size) < (w[idx] / n)
        w[idx] += np.where(decrement, -1, 1)
        just_hit = alive & (w == 0)
        hit_at[just_hit] = step
        alive &= ~just_hit
    return hit_at


print("\n" + "=" * 72)
print("PART B (Q2): Hitting time on hypercube Q_n (the Gray code graph)")
print("=" * 72)
print(f"{'n bits':>8} {'N=2^n':>10} {'mean steps':>14} {'mean/N':>10} {'mean/N^2':>12}", flush=True)
hyper_results = []
for n in range(2, 17):
    t0 = time.time()
    hits = hitting_time_hypercube(n, n_walkers=2048)
    mean = hits.mean()
    N = 2**n
    print(f"{n:>8} {N:>10} {mean:>14.1f} {mean/N:>10.3f} {mean/N**2:>12.2e}", flush=True)
    hyper_results.append(dict(n=n, N=N, mean=mean))
OUT["hypercube_hitting"] = hyper_results

Nh = np.array([r["N"] for r in hyper_results if r["n"] >= 6], float)
Mh = np.array([r["mean"] for r in hyper_results if r["n"] >= 6])
fit_h = np.polyfit(np.log10(Nh), np.log10(Mh), 1)
print(f"\n  Scaling fit (n>=6): hypercube hitting time ~ N^{fit_h[0]:.3f}")
OUT["hypercube_fit_exponent"] = fit_h[0]

print(f"""
  GEOMETRY LADDER (mean hitting time of one marked vertex):
    hypercube Q_n (Gray code graph):  ~ N^{fit_h[0]:.2f}      (log-degree graph)
    cycle Z_N      (repo's model):    ~ N^{fit[0]:.2f}      (degree 2)
    evaporation scaling needed:       ~ N^1.5
  -> N^1.5 sits exactly BETWEEN the cycle (N^2) and hypercube (N^1).

  RETRACTION (after external review, Dec 2): an earlier version of
  this file claimed 'no standard Cayley graph gives exactly N^1.5'.
  That is FALSE. The anisotropic torus Z_a x Z_{{a^3}} (N = a^4) is a
  Cayley graph with mean hitting time -> N^1.5/3, and every exponent
  in [1,2] is reachable via aspect ratio b = a^k (H ~ N^{{2k/(k+1)}}).
  Verified exactly in attack_anisotropic_torus.py. The sqrt(N)
  overhead is therefore NOT excluded as a graph-traversal effect —
  but the aspect ratio (or block split of the Gray code) is a free
  parameter, not a derivation. The Q1 closed form
  S = 640 (ln2)^{{3/2}}/sqrt(pi) * sqrt(N) remains exact as an
  identity of the Hawking/Bekenstein prefactors.
""")


# ---------------------------------------------------------------------
# PART C (Q4): scrambling time on the hypercube — Hayden-Preskill check
# ---------------------------------------------------------------------
print("=" * 72)
print("PART C (Q4): Scrambling (bit-mixing) time vs alignment time")
print("=" * 72)
print("Model: random bit flips on n-bit string; 'scrambled' = every bit")
print("flipped at least once (coupon collector on n bits).")
print(f"{'n bits':>8} {'N=2^n':>12} {'t_scramble':>12} {'n H_n':>10} {'t/(n H_n)':>12}", flush=True)
scramble_results = []
for n in [8, 16, 32, 64, 128, 256, 512]:
    n_walkers = 4096
    # coupons = bits; simulate counts via multinomial-free approach:
    # steps needed ~ n * H_n (exact coupon collector mean)
    # simulate directly:
    flipped = np.zeros((n_walkers, n), dtype=bool)
    done = np.zeros(n_walkers, dtype=bool)
    t_done = np.zeros(n_walkers, dtype=np.int64)
    step = 0
    while not done.all():
        step += 1
        idx = np.where(~done)[0]
        bits = rng.integers(0, n, size=idx.size)
        flipped[idx, bits] = True
        now_done = ~done & flipped.all(axis=1)
        t_done[now_done] = step
        done |= now_done
    N = 2**n
    mean = t_done.mean()
    cc = n * sum(1.0 / k for k in range(1, n + 1))  # exact coupon collector n*H_n
    print(f"{n:>8} {N:>12} {mean:>12.1f} {cc:>10.1f} {mean/cc:>12.4f}", flush=True)
    scramble_results.append(dict(n=n, N=N, t_scramble=mean))
OUT["scrambling"] = scramble_results

print(f"""
  Scrambling time ~ n ln n = log2(N) * ln(log2(N))  (coupon collector,
  exact mean n*H_n). In Planck-time units this is the fast-scrambling
  behavior: t_scramble ~ ln N (up to log-log), vs alignment t ~ N^2/6.

  CONSISTENT UNITS CAVEAT (fixed after external review of be0ebaa):
  n here is the number of BITS the walk scrambles. If the scrambling
  process runs over the same N ~ 1.5e77 horizon bits that the
  alignment walk uses as positions, the coupon collector is over N
  'coupons' and t_scramble ~ N ln N, giving t_align/t_scramble ~
  N/(6 ln N) ~ 10^74 for a solar-mass BH. The earlier 10^150 figure
  mixed N positions (alignment) with log2 N bits (scrambling).
  The qualitative conclusion (scrambling << alignment) survives.
""")

with open("results_geometry_scaling.json", "w") as f:
    json.dump(OUT, f, indent=2, default=float)
print("Results saved to results_geometry_scaling.json")
