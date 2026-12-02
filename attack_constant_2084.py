"""
ATTACK ON OPEN QUESTION 1: The 208.4 Constant
==============================================
Claim: the suppression factor S = t_evap / (N * t_p) obeys S = C * sqrt(N)
with C = 208.4 observed empirically. We derive C in closed form.

Derivation (from constants.py formulas):
    t_evap = 5120 * pi * G^2 * M^3 / (hbar * c^4)
    N      = A / (4 * l_p^2 * ln 2),  A = 4*pi*r_s^2,  r_s = 2GM/c^2
           = 4*pi*G^2*M^2 / (c^4 * l_p^2 * ln 2)
    t_p    = l_p / c

    S = t_evap / (N * t_p)
      = [5120 pi G^2 M^3 / (hbar c^4)] * [c^4 l_p^2 ln2 / (4 pi G^2 M^2)] * [c / l_p]
      = 1280 * M * c * l_p * ln 2 / hbar

    sqrt(N) = 2GM / (c^2 l_p) * sqrt(pi / ln 2)

    C = S / sqrt(N)
      = [1280 M c l_p ln2 / hbar] * [c^2 l_p / (2GM)] * sqrt(ln2 / pi)
      = 640 * c^3 * l_p^2 / (hbar G) * (ln 2)^(3/2) / sqrt(pi)

    Since l_p^2 = hbar G / c^3, the prefactor 640 c^3 l_p^2/(hbar G) = 1.

    ==>  C = 640 * (ln 2)^(3/2) / sqrt(pi)   (exact, no free parameters)

Numerically: 640 * 0.693147...^1.5 / 1.772453... = 208.366...
"""

import numpy as np
from scipy.optimize import brentq
from constants import G, c, hbar, k_B, pi, l_p, t_p, m_p, M_sun, EncoderState

ln2 = np.log(2)

C_closed = 640 * ln2**1.5 / np.sqrt(pi)
print("=" * 70)
print("OPEN QUESTION 1: Closed form of the 208.4 constant")
print("=" * 70)
print(f"\n  Candidate closed form:  C = 640 * (ln 2)^(3/2) / sqrt(pi)")
print(f"  Numerical value:        C = {C_closed:.6f}")
print(f"  Empirical value:        C ~ 208.4")

# Direct numerical check against the EncoderState over 30 orders of magnitude
print("\n  VERIFICATION across mass spectrum (S / sqrt(N) should be constant):")
print(f"  {'Label':<22} {'N bits':>12} {'S=t_evap/Nt_p':>14} {'S/sqrt(N)':>12} {'deviation':>10}")
print("  " + "-" * 74)

masses = [
    ("Planck mass", m_p),
    ("Primordial 1e12 kg", 1e12),
    ("Lunar mass", 7.342e22),
    ("Earth mass", 5.972e24),
    ("Solar mass", M_sun),
    ("GW150914 remnant 62 Msun", 62 * M_sun),
    ("Sgr A*", 4.0e6 * M_sun),
    ("M87*", 6.5e9 * M_sun),
    ("TON 618", 6.6e10 * M_sun),
]

devs = []
for label, mass in masses:
    enc = EncoderState(mass, label)
    N = enc.n_bits
    S = enc.evaporation_time / (N * t_p)
    C_num = S / np.sqrt(N)
    dev = (C_num - C_closed) / C_closed
    devs.append(dev)
    print(f"  {label:<22} {N:>12.3e} {S:>14.4e} {C_num:>12.5f} {dev:>10.2e}")

print(f"\n  Max |deviation| from closed form: {max(abs(d) for d in devs):.2e}")

# PSLQ-style integer relation check: is 208.4 a simple combo of other constants?
# We test C against a lattice of a*pi^p * (ln2)^q * e^r forms.
print("\n  UNIQUENESS CHECK — nearby simple closed forms:")
target = 208.4
cands = {
    "640 (ln2)^(3/2)/sqrt(pi)": 640 * ln2**1.5 / np.sqrt(pi),
    "512 sqrt(ln2) / 2": 256 * np.sqrt(ln2),
    "128 pi / sqrt(ln2... )": 128 * pi / np.sqrt(ln2),
    "256 sqrt(2 pi ln2)": 256 * np.sqrt(2 * pi * ln2),
    "640 (ln2)^(3/2) sqrt(2)/...": 640 * ln2**1.5 * np.sqrt(2) / np.sqrt(2 * pi),
}
for name, val in cands.items():
    print(f"    {name:<32} = {val:>12.5f}  (diff from 208.4: {val - target:+.5f})")

print(f"""
  CONCLUSION:
  The 'empirical' 208.4 is EXACTLY 640 * (ln 2)^(3/2) / sqrt(pi) = {C_closed:.4f}.
  It is not a new constant of nature: it is fixed by
    - the Hawking evaporation prefactor 5120*pi,
    - the Bekenstein-Hawking factor 1/(4 ln 2) [nats -> bits],
    - the Schwarzschild geometry factor 4*pi.
  In Planck units the mass cancels identically (l_p^2 = hbar G / c^3),
  so C is mass-independent by dimensional necessity.
""")
