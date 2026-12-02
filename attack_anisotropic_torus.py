"""
ATTACK: Anisotropic torus / Watson walk rebuttals from the Dec 2 review
========================================================================
The review (walks.py, torus.py) refuted two statements in commit be0ebaa:

  R1. "No standard Cayley graph gives exactly N^1.5" is FALSE.
      Z_a x Z_b (N = a*b) with b = a^3 has mean hitting time
      H -> N^1.5 / 3. Here we verify the claimed closed form

        H = N/(N-1) * [ (b^2-1)/3 + 2b * sum_{j=1}^{a-1} coth(b x_j/2)/sinh x_j ],
        x_j = 2 asinh(sin(pi j / a))

      against the full double-sum spectrum, exact rational solves,
      and Monte Carlo; then check the N^1.5/3 scaling.

  R2. The 3D route: on Z_L^3, H -> G * V with Watson's constant
      G = 1.5163860591519780..., so a walk over V ~ N^1.5 cells gives
      N^1.5 with NO tuned aspect ratio. And exactly:
      t_evap/t_p = 480 * V_s/l_p^3 (flat-space volume bookkeeping).

Also fixes be0ebaa's Q4 number: the 10^150 ratio mixed N positions
(alignment) with log2 N bits (scrambling). With scrambling over the
SAME N bits the ratio is ~10^74.
"""

import numpy as np
from fractions import Fraction
import json

rng = np.random.default_rng(11)
OUT = {}

# ---------------------------------------------------------------------
# R1a: closed-form H vs full spectrum vs exact rational solve
# ---------------------------------------------------------------------
def H_spectrum(a, b):
    """Direct double sum over the full spectrum of H = I - P on Z_a x Z_b."""
    N = a * b
    s1 = np.sin(np.pi * np.arange(a) / a) ** 2
    s2 = np.sin(np.pi * np.arange(b) / b) ** 2
    lam = s1[:, None] + s2[None, :]
    lam[0, 0] = np.inf
    zeta1 = np.sum(1.0 / lam)
    return N / (N - 1) * zeta1

def H_closed(a, b):
    """Claimed single-sum closed form (review's torus.py)."""
    N = a * b
    j = np.arange(1, a)
    x = 2 * np.arcsinh(np.sin(np.pi * j / a))
    S = (b * b - 1) / 3 + 2 * b * np.sum(1 / (np.tanh(b * x / 2) * np.sinh(x)))
    return N / (N - 1) * S

def H_exact_solve(a, b):
    """Exact rational hitting times via Fraction-based Gaussian elimination.
    H(0)=0; for u != 0: H(u) = 1 + (1/4) sum of 4 neighbors."""
    N = a * b
    idx = lambda x, y: (x % a) * b + (y % b)
    # build linear system with Fractions
    A = [[Fraction(0) for _ in range(N)] for _ in range(N)]
    rhs = [Fraction(1) for _ in range(N)]
    for x in range(a):
        for y in range(b):
            u = idx(x, y)
            if u == 0:
                A[0][0] = Fraction(1); rhs[0] = Fraction(0); continue
            A[u][u] = Fraction(1)
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                A[u][idx(x + dx, y + dy)] -= Fraction(1, 4)
    # Gaussian elimination
    for col in range(N):
        piv = next(r for r in range(col, N) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        rhs[col], rhs[piv] = rhs[piv], rhs[col]
        inv = 1 / A[col][col]
        A[col] = [v * inv for v in A[col]]
        rhs[col] *= inv
        for r in range(N):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[col][c] for c in range(N)]
                rhs[r] -= f * rhs[col]
    # mean over uniform nonzero start
    return sum(rhs[1:], Fraction(0)) / (N - 1)

print("=" * 74)
print("R1a: closed form vs full spectrum vs exact rational solve")
print("=" * 74)
print(f"{'a x b':>10} {'spectrum':>16} {'closed form':>16} {'match':>8}")
for (a, b) in [(3, 5), (3, 9), (4, 8), (5, 25), (8, 32), (4, 64), (16, 256)]:
    hs = H_spectrum(a, b)
    hc = H_closed(a, b)
    print(f"{a:>3}x{b:<6} {hs:>16.6f} {hc:>16.6f} {abs(hs-hc) < 1e-8*hs!s:>8}")
    OUT[f"torus_{a}x{b}"] = dict(spectrum=hs, closed=hc)

# exact rational checks quoted in the review
h35 = H_exact_solve(3, 5)
h39 = H_exact_solve(3, 9)
print(f"\n  Exact rational solve: H(Z_3 x Z_5) = {h35}  (review: 520/29 = {Fraction(520,29)})")
print(f"                        H(Z_3 x Z_9) = {h39}  (review: 21168/481 = {Fraction(21168,481)})")
print(f"  match: {h35 == Fraction(520, 29)}, {h39 == Fraction(21168, 481)}")
OUT["exact_3x5"] = str(h35)
OUT["exact_3x9"] = str(h39)

# Monte Carlo on one moderate shape
a, b = 16, 100
N = a * b
n_walkers = 4000
starts = rng.integers(0, N, size=n_walkers); starts[starts == 0] = 1
px, py = starts // b, starts % b
alive = np.ones(n_walkers, bool); hit = np.zeros(n_walkers, np.int64); step = 0
while alive.any():
    step += 1
    i = np.where(alive)[0]
    mv = rng.integers(0, 4, size=i.size)
    px[i] = np.where(mv == 0, (px[i] + 1) % a, np.where(mv == 1, (px[i] - 1) % a, px[i]))
    py[i] = np.where(mv == 2, (py[i] + 1) % b, np.where(mv == 3, (py[i] - 1) % b, py[i]))
    just = alive & (px == 0) & (py == 0)
    hit[just] = step; alive &= ~just
hc = H_closed(a, b)
print(f"\n  MC on Z_{a} x Z_{b}: {hit.mean():.1f} vs closed form {hc:.2f} "
      f"(ratio {hit.mean()/hc:.4f})")
OUT["mc_16x100"] = dict(mc=float(hit.mean()), closed=hc)

# ---------------------------------------------------------------------
# R1b: b = a^3 scaling  -> N^1.5 / 3, refuting the be0ebaa no-go claim
# ---------------------------------------------------------------------
print("\n" + "=" * 74)
print("R1b: Z_a x Z_{a^3} scaling  (review claims H -> N^1.5/3)")
print("=" * 74)
print(f"{'a':>6} {'N=a^4':>14} {'H closed form':>18} {'H/N^1.5':>10} {'local exponent':>15}")
rows = []
for a in [2, 3, 4, 6, 8, 12, 16]:
    b = a**3
    H = H_closed(a, b)
    N = a**4
    rows.append((a, N, H))
    le = ""
    if len(rows) > 1:
        a0, N0, H0 = rows[-2]
        le = f"{np.log(H/H0)/np.log(N/N0):.5f}"
    print(f"{a:>6} {N:>14} {H:>18.1f} {H/N**1.5:>10.5f} {le:>15}")
OUT["aniso_scaling"] = [(int(a), int(N), float(H)) for a, N, H in rows]
print(f"""
  H/N^1.5 -> 1/3 = 0.33333... and local exponents -> 1.5.
  => The review is RIGHT: the anisotropic torus Z_a x Z_{{a^3}} is a
     Cayley graph (of Z_a x Z_{{a^3}}) with mean hitting time N^1.5/3.
     The claim in attack_geometry_scaling.py that 'no standard Cayley
     graph gives exactly N^1.5' is RETRACTED. Every exponent in [1,2]
     is reachable via aspect ratio b = a^k (H ~ N^{{2k/(k+1)}}).
     The sqrt(N) overhead is therefore not excluded as graph
     traversal — but the aspect-ratio choice is a free parameter,
     not a derivation (review's section 6).""")

# ---------------------------------------------------------------------
# R2a: Watson walk on Z_L^3 — H -> G*V, G = 1.516386059151978...
# ---------------------------------------------------------------------
print("\n" + "=" * 74)
print("R2a: 3D torus Z_L^3 — Watson's constant route to N^1.5")
print("=" * 74)
WATSON = 1.5163860591519780
print(f"{'L':>6} {'V=L^3':>10} {'H (spectral)':>16} {'H/V':>10} {'(H/V)/G_watson':>15}")
for L in [8, 16, 32, 64]:
    s = np.sin(np.pi * np.arange(L) / L) ** 2
    # lambda = s_i + s_j + s_k (eigenvalues of I-P on Z_L^3)
    tot = 0.0
    V = L**3
    for i in range(L):
        lam = s[i] + s[:, None] + s[None, :]
        if i == 0:
            lam[0, 0] = np.inf
        tot += np.sum(1.0 / lam)
    H = V / (V - 1) * tot
    print(f"{L:>6} {V:>10} {H:>16.1f} {H/V:>10.5f} {H/V/WATSON:>15.6f}")
    OUT[f"watson_L{L}"] = dict(V=V, H=float(H), ratio=float(H / V / WATSON))
print(f"""
  H/V -> Watson's constant G = {WATSON} (expected visits to origin on Z^3).
  => A walk over V ~ N^1.5 cells in 3D gives H ~ N^1.5 with NO tuned
     aspect ratio — an untuned route to the repo's scaling.""")

# ---------------------------------------------------------------------
# R2b: exact identity t_evap/t_p = 480 * V_s/l_p^3
# ---------------------------------------------------------------------
print("\n" + "=" * 74)
print("R2b: t_evap/t_p = 480 * V_s/l_p^3  (exact, links Q1 constant to volume)")
print("=" * 74)
try:
    import sympy as sp
    M, G_, c_, hbar_ = sp.symbols('M G c hbar', positive=True)
    pi_ = sp.pi
    lp2 = hbar_ * G_ / c_**3
    rs = 2 * G_ * M / c_**2
    Vs = sp.Rational(4, 3) * pi_ * rs**3
    t_evap = 5120 * pi_ * G_**2 * M**3 / (hbar_ * c_**4)
    tp = sp.sqrt(hbar_ * G_ / c_**5)
    lhs = sp.simplify(t_evap / tp)
    rhs = sp.simplify(480 * Vs / lp2**sp.Rational(3, 2) / 1)  # V_s / l_p^3
    rhs = sp.simplify(480 * Vs / (lp2**sp.Rational(3, 2)))
    ratio = sp.simplify(lhs / rhs)
    print(f"  sympy: (t_evap/t_p) / (480 * V_s/l_p^3) = {ratio}")
    # also: V_s/l_p^3 in terms of N
    ln2 = sp.log(2)
    N_sym = 4 * pi_ * G_**2 * M**2 / (c_**4 * lp2 * ln2)
    Vsoverlp3 = sp.simplify(Vs / lp2**sp.Rational(3, 2))
    expr = sp.simplify(Vsoverlp3.subs(M, sp.solve(sp.Eq(N_sym, sp.Symbol('Nn')), M)[0]) if False else Vsoverlp3)
    print(f"  V_s/l_p^3 = {sp.simplify(Vsoverlp3)}")
    print(f"  = (4/3)(ln2)^(3/2)/sqrt(pi) * N^(3/2)  [claimed]")
    # verify numerically
    import math
    def fN(Nv):
        return 4/3 * (math.log(2))**1.5 / math.sqrt(math.pi) * Nv**1.5
    Nv = 1.514e77
    # direct: M from N, then V_s/l_p^3
    Gn, cn, hbarn = 6.67430e-11, 2.99792458e8, 1.054571817e-34
    lp2n = hbarn * Gn / cn**3
    Mn = math.sqrt(Nv * cn**4 * lp2n * math.log(2) / (4 * math.pi * Gn**2))
    rsn = 2 * Gn * Mn / cn**2
    Vsn = 4/3 * math.pi * rsn**3
    direct = Vsn / lp2n**1.5
    print(f"  numeric at N=1.514e77: direct V_s/l_p^3 = {direct:.6e}, "
          f"formula = {fN(Nv):.6e}, ratio = {direct/fN(Nv):.8f}")
    print(f"  and 480 * (4/3) = {480*4/3} -> the Q1 constant 640(ln2)^(3/2)/sqrt(pi)")
    OUT["vol_identity_ratio"] = float(direct / fN(Nv))
except ImportError:
    print("  sympy not installed; numeric check only")
    import math
    Gn, cn, hbarn = 6.67430e-11, 2.99792458e8, 1.054571817e-34
    lp2n = hbarn * Gn / cn**3
    Nv = 1.514e77
    Mn = math.sqrt(Nv * cn**4 * lp2n * math.log(2) / (4 * math.pi * Gn**2))
    rsn = 2 * Gn * Mn / cn**2
    Vsn = 4/3 * math.pi * rsn**3
    t_evapn = 5120 * math.pi * Gn**2 * Mn**3 / (hbarn * cn**4)
    tpn = math.sqrt(hbarn * Gn / cn**5)
    lhs = t_evapn / tpn
    rhs = 480 * Vsn / lp2n**1.5
    print(f"  numeric at N=1.514e77: t_evap/t_p = {lhs:.6e}, 480 V_s/l_p^3 = {rhs:.6e}, ratio = {lhs/rhs:.10f}")
    OUT["vol_identity_ratio"] = lhs / rhs

# ---------------------------------------------------------------------
# Q4 fix: consistent bits-vs-positions accounting
# ---------------------------------------------------------------------
print("\n" + "=" * 74)
print("Q4 FIX: scrambling vs alignment with consistent units")
print("=" * 74)
N_solar = 1.514e77
n_bits = np.log2(N_solar)                      # 256.5 bits of position info
t_align = N_solar**2 / 6                       # ring
t_scramble_positions = N_solar * np.log(N_solar)   # coupon collector over N positions
t_scramble_bits = n_bits * np.log(n_bits) * np.log(2)  # over log2 N bits
print(f"  Solar-mass BH: N = {N_solar:.3e} positions, log2 N = {n_bits:.1f} bits")
print(f"  be0ebaa version (mixed units): t_align/t_scramble(bits) ~ "
      f"{t_align/t_scramble_bits:.2e}  <-- INCONSISTENT")
print(f"  Consistent (scrambling over the same N positions): "
      f"t_align/t_scramble ~ {t_align/t_scramble_positions:.2e}")
print(f"  Qualitative conclusion (scrambling << alignment) survives either way.")
OUT["q4_ratio_consistent"] = float(t_align / t_scramble_positions)
OUT["q4_ratio_old"] = float(t_align / t_scramble_bits)

with open("results_anisotropic_torus.json", "w") as f:
    json.dump(OUT, f, indent=2, default=float)
print("\nResults saved to results_anisotropic_torus.json")
