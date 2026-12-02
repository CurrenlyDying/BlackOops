"""
ATTACK: Random-walk alignment time as a spectral zeta measurement
=================================================================
Claims under test (from external review of BlackOops):

  C1. With P the SRW transition matrix, H = I - P, on a vertex-transitive
      graph the mean hitting time of a fixed target from a uniform start
      over the OTHER vertices is
          E[tau] = N/(N-1) * zeta_H(1),   zeta_H(1) = sum_{lambda>0} 1/lambda
  C2. Ring Z_N: zeta_H(1) = (N^2-1)/6, hence E[tau] = N(N+1)/6 exactly.
      (This conflicts with the (N^2+3N-1)/6 used in attack_geometry_scaling.py
       — we resolve which is right.)
  C3. Periodic square grid L x L (N = L^2) admits a one-bit-flip labeling:
      label(x,y) = gray(x) concat gray(y). Verified exhaustively.
  C4. Grid mean hitting time ~ (N/pi) ln N — SLOWER growth than the
      N^{3/2} evaporation scaling, reversing the ring ordering.
  C5. Area pole: with the lattice Laplacian rescaled to unit physical area,
      sum_{lambda>0} 1/lambda_phys has slope 1/(4*pi) vs ln N on both the
      torus and the round sphere (Weyl law residue).
"""

import numpy as np
import json

rng = np.random.default_rng(7)
OUT = {}

# ---------------------------------------------------------------------
# C1 + C2: ring — exact spectral sum, closed forms, MC spot check
# ---------------------------------------------------------------------
print("=" * 74)
print("C1/C2: RING  zeta_H(1) = sum 1/(1 - cos(2 pi j/N))  vs closed forms")
print("=" * 74)
print(f"{'N':>6} {'zeta_H(1)':>14} {'(N^2-1)/6':>14} {'E=N(N+1)/6':>12} {'old (N^2+3N-1)/6':>18}")
for N in [8, 16, 64, 256, 1024, 4096]:
    j = np.arange(1, N)
    lam = 1.0 - np.cos(2 * np.pi * j / N)          # eigenvalues of H = I - P
    zeta1 = np.sum(1.0 / lam)
    E_new = N * (N + 1) / 6                          # claimed exact mean
    E_old = (N**2 + 3 * N - 1) / 6                   # my earlier (wrong?) formula
    E_spec = N / (N - 1) * zeta1
    print(f"{N:>6} {zeta1:>14.4f} {(N*N-1)/6:>14.4f} {E_new:>12.2f} {E_old:>18.2f}"
          f"   spectral E: {E_spec:.4f}  match: {abs(E_spec - E_new) < 1e-6 * E_new}")
    OUT[f"ring_N{N}"] = dict(zeta_H1=zeta1, closed=(N*N-1)/6, E_spectral=E_spec,
                             E_new=N*(N+1)/6, E_old=(N**2+3*N-1)/6)

# analytic: sum_{j=1}^{N-1} csc^2(pi j/N) = (N^2-1)/3, so zeta_H(1) = (N^2-1)/6
# => E = N/(N-1) * (N^2-1)/6 = N(N+1)/6. Direct average of k(N-k) confirms:
print("\n  Direct combinatorial average of exact hitting times E_k = k(N-k):")
for N in [64, 1024]:
    ks = np.arange(1, N)
    avg = np.mean(ks * (N - ks))
    print(f"    N={N}: <k(N-k)> = {avg:.4f}   N(N+1)/6 = {N*(N+1)/6:.4f}   "
          f"(N^2+3N-1)/6 = {(N**2+3*N-1)/6:.4f}")
print("  -> N(N+1)/6 is exact; (N^2+3N-1)/6 was an arithmetic error in")
print("     attack_geometry_scaling.py (conclusions on exponents unaffected).")

# MC spot check on ring, uniform nonzero start
print("\n  Monte Carlo spot check (uniform nonzero start):")
for N in [64, 200]:
    n_walkers = 20000
    pos = rng.integers(1, N, size=n_walkers)
    alive = np.ones(n_walkers, bool)
    hit = np.zeros(n_walkers, np.int64)
    step = 0
    while alive.any():
        step += 1
        idx = np.where(alive)[0]
        pos[idx] = (pos[idx] + rng.choice([-1, 1], size=idx.size)) % N
        just = alive & (pos == 0)
        hit[just] = step
        alive &= ~just
    print(f"    N={N}: MC mean = {hit.mean():.1f}  vs N(N+1)/6 = {N*(N+1)/6:.1f}"
          f"  (ratio {hit.mean()/(N*(N+1)/6):.4f}, {n_walkers} walkers)")

# ---------------------------------------------------------------------
# C3: one-bit-flip Gray labeling of the torus
# ---------------------------------------------------------------------
print("\n" + "=" * 74)
print("C3: TORUS GRAY LABELING label(x,y) = gray(x)<<k | gray(y)")
print("=" * 74)
def gray(v):
    return v ^ (v >> 1)

gray_ok = True
for k in range(1, 9):                       # L = 2..256
    L = 2**k
    g = gray(np.arange(L))
    lab = (g[:, None] << k) | g[None, :]
    dists = []
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        rolled = np.roll(np.roll(lab, dx, axis=0), dy, axis=1)
        hd = np.bitwise_count(lab ^ rolled)
        dists.append(hd.max() == 1 and hd.min() == 1)
    ok = all(dists)
    gray_ok &= ok
    print(f"  L={L:>4}: all 4 neighbors at Hamming distance exactly 1: {ok}")
print(f"  -> One-bit-flip labeling of the periodic grid CONFIRMED: {gray_ok}")
OUT["grid_gray_one_bit"] = bool(gray_ok)

# ---------------------------------------------------------------------
# C4: grid hitting time from exact spectrum
# ---------------------------------------------------------------------
print("\n" + "=" * 74)
print("C4: TORUS hitting time — exact spectral sum, H = I - P (4-neighbor)")
print("    eigenvalues lambda_jk = sin^2(pi j/L) + sin^2(pi k/L)")
print("=" * 74)
print(f"{'L':>6} {'N=L^2':>10} {'zeta_H(1)':>14} {'E[tau]=N/(N-1)z':>16} {'(N/pi)lnN':>12} {'E/((N/pi)lnN)':>14}")
grid_rows = []
for L in [8, 16, 32, 64, 128, 256]:
    s = np.sin(np.pi * np.arange(L) / L) ** 2
    lam = s[:, None] + s[None, :]
    lam[0, 0] = np.inf                          # remove zero mode
    zeta1 = np.sum(1.0 / lam)
    N = L * L
    E = N / (N - 1) * zeta1
    asym = N / np.pi * np.log(N)
    print(f"{L:>6} {N:>10} {zeta1:>14.2f} {E:>16.2f} {asym:>12.2f} {E/asym:>14.4f}")
    grid_rows.append(dict(L=L, N=N, zeta_H1=zeta1, E_tau=E))

# intercept fit: E ~ (N/pi)(ln N + C)
Ns = np.array([r["N"] for r in grid_rows], float)
Es = np.array([r["E_tau"] for r in grid_rows])
Cvals = Es * np.pi / Ns - np.log(Ns)
print(f"\n  E ~ (N/pi)(ln N + C): fitted C values = {np.round(Cvals, 4)}")
print(f"  gamma + (3/2) ln 2 = {np.euler_gamma + 1.5*np.log(2):.4f} (lattice Green constant)")
row32 = [r for r in grid_rows if r["L"] == 32][0]
print(f"\n  At N=1024 (L=32): exact E[tau] = {row32['E_tau']:.2f}")
print(f"  (external review quoted 2461.34 for '(N/pi) ln N' scaling; the exact")
print(f"   H = I-P spectral value above is the authoritative number for the")
print(f"   4-neighbor walk measured in steps)")
OUT["grid_hitting"] = grid_rows

# MC confirmation on 32x32 torus
L = 32; N = L * L
n_walkers = 20000
starts = rng.integers(0, N, size=n_walkers)
starts[starts == 0] = 1                         # nonzero start (flattened)
px, py = starts // L, starts % L
alive = np.ones(n_walkers, bool)
hit = np.zeros(n_walkers, np.int64)
step = 0
while alive.any():
    step += 1
    idx = np.where(alive)[0]
    mv = rng.integers(0, 4, size=idx.size)
    px[idx] = np.where(mv == 0, (px[idx] + 1) % L, np.where(mv == 1, (px[idx] - 1) % L, px[idx]))
    py[idx] = np.where(mv == 2, (py[idx] + 1) % L, np.where(mv == 3, (py[idx] - 1) % L, py[idx]))
    just = alive & (px == 0) & (py == 0)
    hit[just] = step
    alive &= ~just
print(f"  MC on 32x32 torus: mean = {hit.mean():.1f} vs spectral {row32['E_tau']:.1f}"
      f" (ratio {hit.mean()/row32['E_tau']:.4f})")
OUT["grid_MC_L32"] = dict(mc_mean=float(hit.mean()), spectral=row32["E_tau"])

# ---------------------------------------------------------------------
# C4b: ordering reversal vs evaporation N^{3/2}
# ---------------------------------------------------------------------
print("\n  ORDERING CHECK: grid alignment (N/pi)(ln N + C) vs evaporation N^{3/2}:")
for label, N in [("N=1024", 1024), ("solar-mass BH", 1.514e77)]:
    C = float(Cvals[-1])
    t_align = N / np.pi * (np.log(N) + C)
    t_evap = N**1.5
    print(f"    {label:<14}: t_align/t_evap = {t_align/t_evap:.3e}  "
          f"({'alignment EASIER' if t_align < t_evap else 'alignment HARDER'})")
print("  -> On the 2D grid the repo's 'alignment harder than evaporation'")
print("     conclusion REVERSES for all N beyond ~O(10^2).")

# ---------------------------------------------------------------------
# C5: area pole 1/(4 pi) — torus (unit physical area) and sphere
# ---------------------------------------------------------------------
print("\n" + "=" * 74)
print("C5: AREA POLE — slope of sum 1/lambda_phys vs ln N at unit area")
print("=" * 74)
# Physical Laplacian on unit-area torus: mu_phys = mu_lat / a^2, a^2 = 1/N,
# mu_lat = 4 sin^2(pi j/L) + 4 sin^2(pi k/L) = 4*lambda_H.
# => sum 1/mu_phys = zeta_H(1) / (4N)
torus = []
for L in [16, 32, 64, 128, 256, 512, 1024, 2048]:
    s = np.sin(np.pi * np.arange(L) / L) ** 2
    N = L * L
    # chunked to bound memory at L=2048
    tot = 0.0
    for j0 in range(0, L, 128):
        lam = s[j0:j0+128, None] + s[None, :]
        if j0 == 0:
            lam[0, 0] = np.inf
        tot += np.sum(1.0 / lam)
    T = tot / (4 * N)
    torus.append((L, N, T))
    print(f"  torus L={L:>5}: sum 1/lambda_phys = {T:.8f}   ln N = {np.log(N):.6f}")
lnN = np.log(np.array([t[1] for t in torus], float))
Tv = np.array([t[2] for t in torus])
slope = np.polyfit(lnN[-5:], Tv[-5:], 1)[0]
print(f"  Torus slope vs ln N (last 5 points): {slope:.8f}   1/(4pi) = {1/(4*np.pi):.8f}")
OUT["torus_pole_slope"] = float(slope)

# Round sphere, unit area: R^2 = 1/(4 pi), eigenvalues l(l+1)/R^2 = 4 pi l(l+1),
# multiplicity 2l+1. Cumulative sum vs ln(number of modes below cutoff).
lmax_max = 200000
l = np.arange(1, lmax_max + 1)
term = (2 * l + 1) / (4 * np.pi * l * (l + 1))
Z = np.cumsum(term)
modes = (l + 1) ** 2 - 1                       # total modes through shell l
pick = (l >= 1000)
slope_s = np.polyfit(np.log(modes[pick].astype(float)), Z[pick], 1)[0]
print(f"  Sphere slope vs ln N (l>=1000..{lmax_max}): {slope_s:.8f}   "
      f"1/(4pi) = {1/(4*np.pi):.8f}")
OUT["sphere_pole_slope"] = float(slope_s)
print(f"\n  Both surfaces -> 1/(4 pi) = {1/(4*np.pi):.8f}: the residue of")
print(f"  zeta_Sigma(s) at s=1 is A/(4pi) (Weyl); with A=1 slope is 1/(4pi).")

with open("results_spectral_zeta.json", "w") as f:
    json.dump(OUT, f, indent=2, default=float)
print("\nResults saved to results_spectral_zeta.json")
