# Open Questions and Future Work

This page catalogs unresolved questions, potential tests, and extensions of the Gray Code Universe framework. Contributions addressing these questions are strongly encouraged.

## Core Theory Questions

### 1. The 208.4 Constant

**Question:** Why is the suppression factor exactly $S = 208.4 \times \sqrt{N}$?

**Current Status:** ✅ **SOLVED (Dec 2).** $C = 640\,(\ln 2)^{3/2}/\sqrt{\pi} = 208.373856\ldots$ exactly. Derivation in `attack_constant_2084.py`: substituting $t_{evap}$, $N$, $t_p$ and using $\ell_P^2 = \hbar G/c^3$ makes the mass cancel identically; $C$ is fixed by the Hawking prefactor $5120\pi$, the $1/(4\ln 2)$ nats→bits conversion, and Schwarzschild $4\pi$ geometry. Verified to machine precision ($5\times10^{-16}$) from Planck mass to TON 618. Equivalent volume form: $t_{evap}/t_P = 480\,V_s/\ell_P^3$ ($480 \times 4/3 = 640$), with $V_s = \frac{4\pi}{3}r_s^3$ as flat-space bookkeeping. Not a new constant of nature.

**Approaches:**
- Analyze Gray code traversal on $n$-dimensional hypercube graphs
- Consider geometric prefactors in Planck area definition ($4\pi$, $\ln 2$ conversion)
- Examine connection to √(2π) factors in Gaussian processes (if diffusive)
- Check if 208.4 ≈ some combination of π, e, φ

**Why It Matters:** If 208.4 has a closed-form expression, it would validate the graph-theoretic foundation of the model.

---

### 2. Deriving √N from Gray Code Graph Theory

**Status (Dec 2):** ⚠️ **Underdetermined.** Block-split Gray codes realize *every* hitting-time exponent in $[1,2]$: split $n = n_1 + n_2$ gives exactly the torus $\mathbb{Z}_{2^{n_1}} \times \mathbb{Z}_{2^{n_2}}$, and the $3{:}1$ split gives $H = N^{3/2}/3$. Pure bit-flip Cayley graphs of $(\mathbb{Z}_2)^n$ cannot exceed $O(N\log N)$. So a Gray-code derivation of $\sqrt{N}$ requires an independent principle selecting the $3{:}1$ split (or aspect ratio). See [[Spectral Zeta of the Horizon Walk]].

**Question (revised):** Is there a physical principle that selects the anisotropic / $3{:}1$ block-split geometry for the horizon walk — or is $\sqrt{N}$ purely the Hawking/Bekenstein prefactor ratio (per Q1's solution)?

**What We Know:**
- Reflected Gray code on $n$ bits has cycle length $2^n$
- To change bit $k$, you traverse $2^{k-1}$ positions on average
- For $N = 2^n$ positions, $n = \log_2 N$ bits

**Hypothesis:**
- Full traversal cost: $\sum_{k=1}^{n} 2^{k-1} = 2^n - 1 = N - 1$
- But evaporation releases $N$ bits over time $\propto N^{1.5}$
- Need to account for **simultaneous unwinding** of multiple bit positions

**Suggested Test:**
- Implement explicit Gray code graph traversal simulation
- Count flips required to release each bit sequentially
- Compare to random walk on Cayley graph of $\mathbb{Z}_N$

**References:**
- Savage, C. (1997). "A Survey of Combinatorial Gray Codes." *SIAM Review*
- [[Cayley Graphs [EXTENDED]]] — Graph structure of cyclic groups
- [[Gray Code as Hamiltonian Path [EXTENDED]]] — Graph perspective

---

### 3. POV-Dependent Photon Intensity

**Question:** Does the encoder model predict observable variations in photon intensity based on relative motion?

**Intuition from Problem Statement:**
When you rotate an encoder by its minimal angular resolution (one tick), your informational trajectory through spacetime traces a "pie-slice" in phase space. If information is decoded **relative to your POV AND the photon's POV**, intensity might vary.

**Formalization Needed:**
1. Define "informational trajectory" precisely (worldline in phase space?)
2. Map angular resolution $\Delta\Omega = 4\pi/N$ to observable quantities
3. Compute intensity variation: $\Delta I / I = f(\Delta\Omega, v_{relative})$
4. Compare to known effects: Doppler shift, aberration, gravitational redshift

**Testability:**
- Stellar photometry: does $I(t)$ for binary stars show anomalies?
- Quasar variability: encoder-predicted intensity fluctuations?
- CMB temperature variations: encoder corrections to recombination?

**Caution:** Need to distinguish from known GR effects. Look for $N$-dependent corrections.

---

### 4. Information Scrambling Time vs Alignment Time

**Question:** How does the Hayden-Preskill scrambling time relate to encoder alignment time?

**Known Result (Hayden-Preskill 2007):**
Black hole scrambles information in time:
$$t_{scramble} \sim \frac{r_s \ln(S_{BH})}{c} = \frac{r_s \ln(N)}{c}$$

For solar-mass BH: $t_{scramble} \sim 10^{-4}$ s (milliseconds).

**Encoder Model:**
Alignment time: $t_{align} \sim N^2 t_p$

For solar mass: $N \sim 10^{77}$, so $t_{align} \sim 10^{154} \times 10^{-44}$ s $\sim 10^{110}$ s.

**The Gap:** Scrambling is logarithmic in $N$, alignment is polynomial in $N$.

**Resolution:**
- Scrambling = mixing of bits on the horizon (fast)
- Alignment = reaching the singularity (slow)
- These are different processes — scrambling might happen first, then information gets stuck on the horizon in scrambled form

**Test:** Simulate bit mixing on encoder surface. Does it reproduce $t \sim \ln N$ scaling?

**Result (Dec 2):** ✅ Yes — bit mixing is the coupon collector, $t_{scramble} = n H_n \sim n \ln n$ exactly (measured ratio $\approx 1.000$ for $n = 8 \ldots 512$; see `attack_geometry_scaling.py` Part C). With consistent units (scrambling over the same $N$ horizon bits the alignment walk uses), $t_{align}/t_{scramble} \sim N/(6\ln N) \approx 10^{74}$ for a solar-mass BH. The qualitative gap survives.

**References:**
- Hayden, P. & Preskill, J. (2007). "Black holes as mirrors." *JHEP* 09, 120
- Sekino, Y. & Susskind, L. (2008). "Fast Scramblers." *JHEP* 10, 065

---

### 5. Kerr Black Holes and Ring Singularities

**Question:** How does rotation affect the encoder model?

**Kerr Geometry:**
- Angular momentum: $J$
- Ring singularity at $r = 0$, $\theta = \pi/2$ (not a point)
- Ergosphere: region where spacetime is dragged faster than light

**Encoder Model Extension:**
- Point singularity = 1-bit recursive loop
- Ring singularity = multi-bit loop? $N_{loop} = f(J)$?
- Does rotation reduce alignment barrier (easier to hit a ring than a point)?

**Testable Predictions:**
- Evaporation rate vs $J$: does $t_{evap}(J) < t_{evap}(J=0)$?
- Information extraction: can you extract information via Penrose process?
- Frame dragging: does it affect alignment probability?

**Partial result (Dec 2, `attack_observables.py`):** at fixed mass, $N(a_*)/N(0) = (1+\sqrt{1-a_*^2})/2$ — extremal spin *halves* the encoder positions while Page's lifetime enhancement grows ($\times 22$ at $a_*=0.99$, $\times 10^2$–$10^3$ near extremality, since $T_H \to 0$). So the encoder predicts $t_{evap}(J) > t_{evap}(0)$ — spin slows unwinding; Penrose extraction is a separate classical channel.

**References:**
- Kerr, R. P. (1963). "Gravitational Field of a Spinning Mass." *Phys. Rev. Lett.* 11, 237
- Penrose, R. (1969). "Gravitational collapse: the role of general relativity." *Nuovo Cim.* 1, 252
- [[Kerr Black Holes]] — Detailed rotating BH physics

---

### 6. Quantum Superposition and Entanglement

**Question:** The encoder model treats positions classically. What happens when bits are in superposition?

**Current Model:**
- Encoder has $N$ **definite** positions
- Random walk is **classical** (probability distribution over positions)

**Quantum Reality:**
- Qubits can be in superposition: $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$
- Horizon has $N$ qubits → $2^N$-dimensional Hilbert space
- Alignment probability might be fundamentally different

**Entanglement Structure:**
- Ryu-Takayanagi formula: entanglement entropy of a region equals area of minimal surface
- Does encoder model encode entanglement structure? How?

**Suggested Approach:**
- Extend encoder to quantum random walk (unitary evolution on cyclic group)
- Compare return time for quantum vs classical walker
- Check if quantum speedup affects alignment barrier

**Result (Dec 2, `attack_quantum_observational.py`):** ✅ Simulated. A continuous-time quantum walk on $\mathbb{Z}_N$ with repeated absorption measurement aligns in mean time $\propto N^{1.0}$ (vs classical $N^2/6$) — ballistic spreading. The quantum speedup does not rescue the alignment barrier; it weakens it by another power of $N$, putting alignment $\sqrt{N}$ *below* evaporation even on the ring. On the 2D grid the classical barrier is already gone ($N\ln N$), so the "alignment barrier" survives in no geometry once quantum mechanics is included.

**References:**
- Ryu, S. & Takayanagi, T. (2006). "Holographic Derivation of Entanglement Entropy." *Phys. Rev. Lett.* 96, 181602
- [[Qubits vs Classical Bits]] — Quantum information fundamentals
- [[Quantum Error Correction]] — Connection to holography

---

## Observational Tests

### 7. EHT Shadow Size Comparison

**Question:** Do Event Horizon Telescope measurements match encoder predictions?

**EHT Results:**
- M87*: Shadow diameter $\approx 42 \pm 3$ μas → $r_{shadow} \approx 2.6 r_s$ (Kerr metric prediction)
- Sgr A*: Shadow diameter $\approx 52 \pm 2$ μas → $r_{shadow} \approx 2.6 r_s$

**Encoder Prediction:**
- Does $N$-dependent quantum correction affect $r_{shadow}$?
- For M87*: $N \sim 10^{97}$ bits → quantum corrections negligible?
- Look for deviation at smaller black holes (stellar mass)?

**Test:** Compute encoder-corrected shadow size. Compare to Kerr metric prediction. Check if deviation is observable.

**Result (Dec 2, `attack_quantum_observational.py`):** Any single-bit correction is $\sim 1/N$ fractional: $10^{-97}$ for M87*, $10^{-91}$ for Sgr A*, $10^{-80}$ for Cygnus X-1. Unobservable by $\gtrsim 80$ orders of magnitude; the same $1/N$ floor kills Q3 (POV intensity: single-bit angular quantum $\theta \sim 10^{-40}$ rad vs Doppler $\Delta I/I \sim 10^{-7}$) and Q9 (CMB pixelation $\sim 10^{-122}$, an entropy floor not a $C_\ell$ feature). The *only* potentially measurable regime is Q11 (analog BEC horizons): $N_{eff} \sim A/\xi^2 \sim 10^3$–$10^5$, so a $\sqrt{N}$ suppression would be a factor of 30–300 in phonon statistics.

**Data:** EHT releases all data products publicly. See [[EHT Data Products [EXTENDED]]].

**References:**
- Event Horizon Telescope Collaboration (2019). "First M87 Event Horizon Telescope Results I." *ApJ Letters* 875, L1
- Event Horizon Telescope Collaboration (2022). "First Sagittarius A* Event Horizon Telescope Results I." *ApJ Letters* 930, L12

---

### 8. LIGO Merger Signals

**Question:** Do gravitational wave signals from binary black hole mergers show encoder-predicted features?

**Potential Signatures:**
- Final mass $M_f$ and spin $a_f$ from encoder unwinding dynamics
- Ringdown frequency: $\omega_{ringdown} \sim c / r_s$ — does $N$ affect this?
- Information content change: $\Delta N = N_1 + N_2 - N_f$ (should be released as GWs + photons)

**Test:**
- Fit LIGO events (e.g., GW150914: 36 M☉ + 29 M☉ → 62 M☉, 3 M☉ radiated)
- Check if $\Delta N = 3 M_\odot$ worth of bits matches waveform energy

**Result (Dec 2, `attack_observables.py`):** GW150914: $N_f - (N_1 + N_2) = +2.69\times10^{80}$ bits — the remnant horizon holds *more* bits than the progenitors combined (area theorem: entropy increases 81%). There is no information deficit to radiate; $E_{rad}/(k_B T_H) = 4.1\times10^{79}$ thermal bits is the same order as the horizon increase. Pure GR bookkeeping is consistent; an encoder-specific signature would need sub-percent ringdown precision.

**Data:** LIGO/Virgo/KAGRA public strain data at GWOSC (gwosc.org).

**References:**
- LIGO/Virgo Collaboration (2016). "Observation of Gravitational Waves from a Binary Black Hole Merger." *Phys. Rev. Lett.* 116, 061102
- [[LIGO Public Data [EXTENDED]]] — How to access GW data

---

### 9. CMB Temperature Fluctuations

**Question:** Does the encoder model predict corrections to CMB spectrum?

**Recombination Epoch:**
- $z \sim 1100$, $T \sim 3000$ K
- Universe becomes transparent, photons decouple
- Encoder model: information storage at Planck scale — does this affect photon statistics?

**Potential Signatures:**
- Non-Gaussianity in temperature fluctuations
- Anomalies at small scales (high $\ell$ in power spectrum)
- Discrete "pixelation" effects from Planck area?

**Test:**
- Compute encoder-predicted corrections to $C_\ell$ (angular power spectrum)
- Compare to Planck satellite data

**Data:** Planck Legacy Archive (pla.esac.esa.int).

**References:**
- Planck Collaboration (2020). "Planck 2018 results I." *A&A* 641, A1
- [[Planck CMB Data [EXTENDED]]] — CMB data products

---

## Model Extensions

### 10. Cosmological Constant (Dark Energy)

**Question:** How does the encoder model work in de Sitter space (Λ > 0)?

**Current Model:** Assumes asymptotically flat spacetime ($\Lambda = 0$).

**Reality:** $\Lambda \approx 1.1 \times 10^{-52}$ m⁻².

**Implications:**
- Cosmological horizon at $r_\Lambda \sim 1/\sqrt{\Lambda} \sim 10^{26}$ m
- Maximum entropy: $S_\Lambda \sim r_\Lambda^2 / l_p^2 \sim 10^{122}$ (10¹²² bits!)
- Does the universe have a finite encoder size?

**Result (Dec 2, `attack_quantum_observational.py`):** the cosmological horizon is an encoder of fixed size $N_\Lambda = 1.57\times10^{122}$ bits at $T_{dS} = 3.8\times10^{-30}$ K (Gibbons–Hawking). Exact de Sitter has no evaporation analog (the static patch is in equilibrium). Walk times on it: ring $N^2 t_p \sim 10^{202}$ s, grid $N\ln N\, t_p \sim 10^{83}$ s — both far below the Poincaré recurrence time $\sim 10^{4.7\times10^{121}}$ s.

**Test:** Extend encoder model to de Sitter background. Does it predict observable cosmological effects?

**References:**
- Gibbons, G. W. & Hawking, S. W. (1977). "Cosmological event horizons, thermodynamics, and particle creation." *Phys. Rev. D* 15, 2738

---

### 11. Analog Gravity Experiments

**Question:** Can we test encoder predictions in laboratory analog black holes?

**Analog Gravity:**
- Sound waves in BEC (Bose-Einstein Condensate) experience "sonic horizon"
- Effective metric: $ds^2 = -c_s^2 dt^2 + dx^2$ where $c_s = \sqrt{\partial p / \partial \rho}$ (sound speed)
- When flow velocity $v > c_s$: sonic event horizon forms

**Encoder Model in Analog System:**
- Planck area → lattice spacing of condensate
- Hawking radiation → phonon emission
- Alignment → phonon reaching "singularity" (center of vortex)

**Test:** Measure phonon statistics. Check if suppression factor $\propto \sqrt{N}$.

**Advantages:** Controllable, repeatable, no 10⁶⁷ year wait times.

**References:**
- Steinhauer, J. (2016). "Observation of quantum Hawking radiation and its entanglement in an analogue black hole." *Nature Physics* 12, 959
- [[Analog Gravity [EXTENDED]]] — Laboratory black holes

---

### 12. GPU Acceleration and Heavy Parameter Sweeps

**Question:** Can we push Monte Carlo to $N \sim 10^6$ or higher to verify scaling?

**Current Limit:** Python + NumPy on CPU, $N \lesssim 10^3$ practical.

**Bottleneck:** Random walk simulation requires $O(N^2)$ steps, each with random number generation.

**Status (Dec 2):** ✅ **Largely moot — exact spectral sums replace Monte Carlo.** Mean hitting times on the ring, tori, hypercube, and 3D grids are exact one-dimensional sums evaluable in milliseconds at any $N$ (`attack_spectral_zeta.py`, `attack_anisotropic_torus.py`); vectorized NumPy already verified the cycle scaling to $N=2000$ and exact formulas cover arbitrary $N$. GPU Monte Carlo would only help for graphs without spectral symmetry (e.g., noisy/disordered encoders).

**Solutions (if needed for non-symmetric graphs):**
- CuPy: Drop-in replacement for NumPy on NVIDIA GPUs
- JAX: JIT compilation + auto-vectorization
- Numba: CPU parallelization with `@jit` decorator

**Test:** Rewrite `test_alignment.py` with GPU acceleration. Run $N = 10^4, 10^5, 10^6$. Check if scaling holds.

**Expected Compute:**
- $N = 10^6$: $\sim 10^{12}$ steps per sample
- 100K samples: $10^{17}$ operations
- On A100 GPU (20 TFLOPS): ~5 million seconds ≈ 60 days (single run)
- Batch parallelization: 60 GPUs × 1 day

**Worth It?** Would extend verification to $N \sim 10^6$, closer to real BHs (though still far from $10^{77}$).

**References:**
- [[GPU Acceleration with Python [EXTENDED]]] — CuPy, JAX, Numba
- [[Google Colab Setup Guide [EXTENDED]]] — Free GPU access

---

## Theoretical Extensions

### 13. Loop Quantum Gravity Connection

**Question:** Does LQG's quantized area spectrum match encoder bit positions?

**LQG Prediction:**
Area eigenvalues:
$$A_j = 8\pi \gamma l_p^2 \sqrt{j(j+1)}$$
where $j$ is spin quantum number, $\gamma \approx 0.2375$ (Immirzi parameter).

**Encoder Model:**
Each bit = one Planck area $l_p^2$ (up to factors of 4π).

**Question:** Are encoder positions = LQG area eigenstates?

**Partial result (Dec 2, `attack_observables.py`):** In the ABCK counting, the smallest puncture ($j=\tfrac12$) has area $A_{1/2} = 4\ln 2\,\ell_P^2$ and carries $\ln 2$ nats $= 1$ bit — so *one LQG puncture = one Bekenstein-Hawking bit exactly* (with $\gamma = \ln 2/(\pi\sqrt{3})$). In the DL/Meissner counting ($\gamma \approx 0.2375$) the minimal cell is $5.17\,\ell_P^2$ per bit. Either way the match is by construction of $\gamma$, and "one position = $\ell_P^2$" is off by $2.77$–$5.17\times$ — the encoder position corresponds to one *bit*, not one Planck area.

**Test:**
- Map $N$ encoder bits onto LQG spin network
- Check if alignment dynamics match LQG black hole evaporation models
- Ashtekar-Baez quantum horizon entropy: $S = \gamma \sum_i \sqrt{j_i(j_i+1)}$

**References:**
- Rovelli, C. (1996). "Black Hole Entropy from Loop Quantum Gravity." *Phys. Rev. Lett.* 77, 3288
- [[Loop Quantum Gravity and Black Holes [EXTENDED]]] — LQG black holes

---

### 14. Causal Set Theory

**Question:** Is the encoder model compatible with causal set structure?

**Causal Sets:**
- Spacetime = partially ordered set (poset) of events
- Discrete at Planck scale ($\sim 1$ event per Planck volume $l_p^3$)
- Order relation = causal structure (lightcone connectivity)

**Encoder Model:**
- Inherently discrete ($N$ finite positions)
- Gray code = partial order on bit strings (Hamming distance = 1)

**Question:** Is Gray code graph = causal set?

**Test:**
- Construct causal set for black hole horizon
- Map encoder positions onto causet elements
- Check if Gray code transitions respect causal order

**References:**
- Bombelli, L. et al. (1987). "Space-time as a causal set." *Phys. Rev. Lett.* 59, 521
- [[Causal Set Theory [EXTENDED]]] — Discrete spacetime

---

### 15. Verlinde's Entropic Gravity

**Question:** Can encoder dynamics derive gravitational force?

**Verlinde's Idea (2011):**
Gravity is not fundamental — it's an entropic force arising from information storage on holographic screens.

Force on mass $m$ near screen:
$$F = T \frac{\Delta S}{\Delta x} = \frac{2\pi m c}{\hbar} k_B T$$

where $T$ is screen temperature (generalized Unruh temperature).

**Encoder Model:**
- Screen = horizon with $N$ bits
- Temperature = Hawking temperature $T_H$
- Entropy change = bit flips on encoder

**Question:** Do encoder bit-flip dynamics reproduce $F = ma$ for test masses?

**Test:** Simulate encoder response to external mass. Check if emergent force matches Newton's law.

**Result (Dec 2, `attack_quantum_observational.py`):** $F = T\,\Delta S/\Delta x$ with Unruh $T$ reproduces $F = ma$ to machine precision (ratio $1.0000000000$) — but the identity is *circular*: $T_U$ and $\Delta S/\Delta x$ share the same factor $\hbar/(2\pi k_B c)$, so the algebra returns Newton's law by construction. What the encoder adds is discretization: force comes in one-bit quanta, a relative correction $\sim 1/N$ — unmeasurable, same suppression as Q7/Q9.

**References:**
- Verlinde, E. (2011). "On the Origin of Gravity and the Laws of Newton." *JHEP* 04, 029
- [[Verlinde's Entropic Gravity [EXTENDED]]] — Gravity from information

---

## Data and Reproducibility

### 16. Standardized Black Hole Catalog

**Question:** Which black holes should we use as reference test cases?

**Suggested Standards:**
- **Stellar mass:** Cygnus X-1 (15 M☉), GW150914 components (36 M☉, 29 M☉)
- **Intermediate mass:** HLX-1 (10⁴ M☉), candidate in NGC 1277
- **Supermassive:** Sgr A* (4×10⁶ M☉), M87* (6.5×10⁹ M☉), TON 618 (6.6×10¹⁰ M☉)

**Why It Matters:** Community needs agreed-upon test cases to compare predictions.

**Action Item:** ✅ **Done (Dec 2).** `black_hole_catalog.json` — 12 reference BHs across stellar (Cygnus X-1, GW150914 components/remnant, Gaia BH3), intermediate (HLX-1, GW190521), supermassive (Sgr A*, M87*, TON 618, NGC 1277), and primordial/theoretical (evaporating PBH, Planck remnant), with uncertainties and citations; all validated to instantiate as `EncoderState`.

**See Also:** [[Known Black Hole Masses [EXTENDED]]]

---

### 17. Colab Notebook for Community Validation

**Question:** How can non-programmers test the framework?

**Solution:** Interactive Jupyter notebook on Google Colab:
- Pre-loaded code, zero installation
- Sliders for $M$, $N$, sampling parameters
- Real-time plots (log-log scaling, phase transition, alignment time)
- "Run heavy sim" button (uses Colab's free GPU)

**Action Item:** Create `BlackOops_Colab.ipynb` and link from README.

**See Also:** [[Google Colab Setup Guide [EXTENDED]]]

---

## Open Challenges for the Community

### Easy (Undergrad/Hobbyist Level)
1. Implement encoder model in another language (Julia, Rust, C++)
2. Add more black holes to test suite (intermediate mass, primordial)
3. Create visualization: animated encoder unwinding during evaporation
4. Port to WebAssembly for browser-based demo

### Medium (Grad Student Level)
1. Derive 208.4 constant from graph theory
2. Extend to Kerr black holes (rotating encoder)
3. GPU-accelerated Monte Carlo for $N \sim 10^6$
4. Fit EHT shadow data with encoder corrections

### Hard (Postdoc/Faculty Level)
1. Formal proof of $\sqrt{N}$ overhead from Gray code traversal
2. Quantum encoder model (superposition + entanglement)
3. Derive POV-dependent intensity formula
4. Connect to LQG spin networks or causal sets

### Very Hard (Open Research Problems)
1. Derive encoder model from first principles (not analogy)
2. Resolve firewall paradox in encoder framework
3. Extend to cosmological horizons (de Sitter space)
4. Make falsifiable prediction distinguishable from GR

---

## How to Contribute

See [[How to Contribute]] for:
- Adding tests to `test_core.py` or `test_alignment.py`
- Running heavy sims on Colab/cluster
- Submitting results from alternative parameter regimes
- Proposing new encoder models (Kerr, charged, cosmological)

---

## See Also

- [[The Gray Code Universe Hypothesis]] — Core framework
- [[Key Results Summary]] — What we know so far
- [[How to Contribute]] — Get involved
- [[Glossary]] — Technical term reference

## References

1. Hayden, P. & Preskill, J. (2007). "Black holes as mirrors: quantum information in random subsystems." *JHEP* 09, 120
2. Event Horizon Telescope Collaboration (2019). "First M87 Event Horizon Telescope Results." *ApJ Letters* 875, L1
3. LIGO/Virgo Collaboration (2016). "Observation of Gravitational Waves from a Binary Black Hole Merger." *Phys. Rev. Lett.* 116, 061102
4. Planck Collaboration (2020). "Planck 2018 results." *A&A* 641, A1
5. Verlinde, E. (2011). "On the Origin of Gravity and the Laws of Newton." *JHEP* 04, 029
6. Rovelli, C. (1996). "Black Hole Entropy from Loop Quantum Gravity." *Phys. Rev. Lett.* 77, 3288
7. Steinhauer, J. (2016). "Observation of quantum Hawking radiation in an analogue black hole." *Nature Physics* 12, 959
