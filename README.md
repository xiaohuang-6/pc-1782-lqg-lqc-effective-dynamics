# PC-1782 (Partial Result): Audited LQC Baseline, RK4 Secular Drift Theorem, mLQC-I/II Classification, $\mu_0$ Obstruction, and Han–Liu $\mu_{\min}$ Defect

> **Honest Scope Notice.** This repository is a **partial result** for Physics Commons problem `PC-1782` (*Dynamical derivation of loop quantum cosmology from full loop quantum gravity*). It does **not** derive the $\bar\mu$-scheme dynamically from a non-graph-changing full $(3+1)$-dimensional LQG quantum Hamiltonian constraint operator. In particular, the original archived program `archive/solve.cpp` integrates only the standard symmetry-reduced effective flat-FLRW LQC ODE (no derivation from full LQG).

## Key Results

1. **Full audit & deterministic repair of the 4-shard baseline (`archive/` and `src/solve_fixed.cpp.gz`).**
   - Byte-faithful archive of `archive/solve.cpp` and `archive/results_0..3.json.gz` (8,192 rows, $g = 3(1+w) \in [2.25, 5.25)$, $w \in [-0.25, 0.75)$, $T \in [40, 80)$, $N = 32{,}768$).
   - Line-by-line defects documented and fixed in `src/solve_fixed.cpp.gz`: non-standard `<bits/stdc++.h>`, missing CLI checks, dead `G()` and unused `R`/state slots, `-99` sentinel initialization leaking into `id==1782`, `setprecision(11)` truncation (upgraded to `17`), omitted `j=0` bounce point, missing `H` and relative scale-factor errors, fixed `N` independent of $(g, T)$, missing $w = -1$, $w = 1$, phantom $w < -1$, and pre-bounce branch $t < 0$.
   - Full 8,192-row replay matches archived outputs within `setprecision(11)` printing rounding (`max |Δa| = 5.08e-10`, `max |ΔC| = 1.96e-15`).
2. **Primary-source citation correction.**
   - Problem metadata entry `settled[0]` cites `https://arxiv.org/abs/1710.04031` for Assanioussi, Dapor, Liegener, and Pawlowski (2018); direct retrieval shows `1710.04031` is a 2017 bibliometrics paper by Haunschild, Hug, Brändle, and Bornmann. The actual primary papers are `arXiv:1706.09833`, `arXiv:1710.04015`, `arXiv:1801.00768`, and `arXiv:1906.05315`.
3. **Six rigorous theorems proved in [`proof.md`](proof.md) (explicit assumptions, zero fits called theorems) and verified on a 128-core CPU compute node:**
   - **Theorem 1:** Exact first integral $I = H^2 - \rho(1-\rho)$, global $C^\infty$ closed-form solution for all $g \in \mathbb{R}$ (bounce for $g>0$, static equilibrium for $g=0$, Big-Rip-free maximum-scale-factor turnaround for phantom $g<0$), $|H|_{\max} = 1/2$, and bounded Ricci scalar $R = 3\rho[(4-g)+(2g-4)\rho]$ with $R(0) = 3g$.
   - **Theorem 2:** Exact RK4 time-rescaling invariance in $\xi = gt/2$, polynomial secular drift law $a_n - a(t_n) \sim \frac{a(t_n)\xi_n^2}{3g}\,\delta I_b$ (reproducing the worst archived error `-5.947e-7` vs. `-5.946e-7`, max rel error $0.49\%$ across 8,192 rows), spurious numerical cosmological constant $\Lambda_{\mathrm{num}} = 3\,\delta I_b$ causing a fake Big Crunch at $T_{\mathrm{turn}} = \pi/(g\sqrt{|\delta I_b|}) = 24.73$ (observed $24.8$) in our breakdown control, and machine-precision elimination via $u = a^g$ Velocity-Verlet (`9.68e-12` worst replay error across all 8,192 rows, in shard 0; `1.03e-12` in shard 3; `2.66e-15` at $w=1$).
   - **Theorem 3:** Unified derivation of mLQC-I (`1706.09833`, `1801.00768`, `1906.05315`, `1801.07313`, `2405.12296`), mLQC-II (`1807.05236`, `2405.12296`), and standard LQC modified Friedmann equations, with explicit physical distinction: **only mLQC-I** matches the full-LQG complexifier coherent-state effective Hamiltonian of Dapor and Liegener (`1706.09833`, `1801.00768`), whereas per `1807.05236` **mLQC-II is not a full-LQG effective Hamiltonian** but a symmetry-reduced loop-cosmology quantization by Yang, Ding, and Ma (Phys. Lett. B 682, 1 (2009)). **Already published:** `(3.5)`, `(3.6)`, $G_\alpha = \alpha G$, emergent $\Lambda_{\mathrm{eff}} = 8\pi G\alpha\rho_\Lambda$, sign flip at $\gamma_* = 1/\sqrt{5}$, and BBN bound $\gamma \le 1/\sqrt{47}$ (`1801.07313`, eqs. 2.19, 2.26, 2.30–2.33 and Sec. II.B); `(3.7)` (equivalent to `1807.05236`, eq. 2.11); $\rho_c^{\mathrm{I}}$ (`1801.07313`) and $\rho_c^{\mathrm{II}}$ (`1807.05236`, eq. 2.14); and `(3.11)` (`1906.05315`, eq. 96). **New or newly explicit here:** the geometric-mean identity $\sqrt{\rho_c^{\mathrm{I}}\rho_c^{\mathrm{II}}} \equiv \rho_c$ ($\rho_c^{\mathrm{I}} = 0.096837$, $\rho_c = 0.409203$, $\rho_c^{\mathrm{II}} = 1.729166\,\rho_{\mathrm{Pl}}$ at Meissner $\gamma_{\mathrm{DL}} = 0.237532957965921$), rewriting `(3.6)` with the smooth product $\Lambda_{\mathrm{eff}} = 0.519939\,\ell_{\mathrm{Pl}}^{-2}$ to remove the $0/0$ pole in $\alpha\rho_\Lambda$ at $\gamma_* = 1/\sqrt{5}$ and computing the exact $-\frac{17}{16}r_{\mathrm{I}}^2$ leading matter correction `(3.9)`, the unified low-$\rho$ expansion `(3.10)` ($-1$, $-(4+3\gamma^2)$, and $(3\gamma^2-1)/4$ flipping sign at $\gamma = 1/\sqrt{3}$), and the explicit bounce-centered shift $\phi_0$ in `(3.11)` (verified to `1.83e-15` post and `7.11e-15` pre).
   - **Theorem 4:** Fiducial-cell scaling $\rho_B \propto \ell^{-2g(1+2\alpha)/(g-2-4\alpha)}$ for $\mu(p) = \mu_0 p^\alpha$, uniqueness of $\alpha = -1/2$ ($\bar\mu$-scheme), and late-time breakdown of fixed-graph ($\alpha = 0$) truncations for $w < -1/3$. **Prior work & limited novelty:** Corichi and Singh (`0805.0136`, Phys. Rev. D 78, 024034 (2008)) already prove uniqueness of $m = \alpha = -1/2$ for a massless scalar (eq. 51) and give the general-$w$ late-time scaling including failure of $\mu_0$ for $w < -1/3$ (eqs. 58–59). Novelty here is limited to generalizing `(4.2)`–`(4.3)` to arbitrary constant $w$ ($g > 2 + 4\alpha$) and general continuous bounded holonomy profiles $F(\theta)$ (covering LQC, mLQC-I, and mLQC-II), plus the explicit late-time de Sitter ($g = 0$) boundedness ($\alpha \le -1/2$) vs. cell-invariance ($\alpha = -1/2$) condition.
   - **Theorem 5:** Exact non-canonical $\mu(p)$-substitution defect proportional to $2F(\theta) - \theta F'(\theta)$ (vanishing iff $\alpha = 0$ or GR), canonical restoration in $(v, b)$, and exact dust-conservation defect $\dot\rho_{\mathrm{dust}}/(-3H\rho_{\mathrm{dust}}) = \frac{1}{3}(1 + uF'(u)/F(u)) = 1 - \frac{2(4+3\beta^2)}{9}u^2 + O(u^4)$ in the Han–Liu (`2101.07659`) $\mu_{\min}$-scheme (verified to $\le 6.7\times 10^{-16}$).
   - **Theorem 6:** Uniform bounce-normalized bounds $0 \le H_{\mathrm{post}}^2/H_{\mathrm{LQC}}^2 - 1 \le \gamma^2/(1+\gamma^2)$ ($5.34\%$ at $\gamma_{\mathrm{DL}}$) and $1 \le H_{\mathrm{II}}^2/H_{\mathrm{LQC}}^2 \le 1 + 2\gamma^2$ ($11.28\%$ at $\gamma_{\mathrm{DL}}$), plus fixed-$\rho$ deviations $-3(1+\gamma^2)\rho/\rho_c$ and $+\frac{3}{4}(1+\gamma^2)\rho/\rho_c$.

## Repository Layout

- `proof.md`: Complete conventions dictionary, citation erratum, Theorems 1–6, numerical verification summary, and open-problem boundary.
- `summary.json`: Machine-readable summary of audited quantities, constants, and open gaps.
- `log.md`: Chronological UTC audit, literature check, derivation, compute-node run, and verification log.
- `archive/`: Byte-faithful `solve.cpp`, `results_0..3.json.gz`, and `archive_manifest.json`.
- `src/solve_fixed.cpp.gz`: Repaired C++17 + OpenMP solver.
- `data/`: `converged_results.json.gz` (from 128-core CPU compute-node run) and `data_manifest.json`.
- `scripts/run_reproduce.sh`: Sanitized build-and-run reproduction script.
- `verify.py`, `verify.sh`, `check_output.txt`: Pure Python 3 stdlib deterministic verifier and recorded output.
- `tests/tamper_test.py`: 17 targeted negative-control tamper tests.
- `MANIFEST.json`: SHA-256 and byte-length manifest for repository files.
- `LICENSE`: Apache-2.0 for code; CC BY 4.0 for prose, proofs, documentation, and data.

## Reproducing Verification

```bash
PYTHONDONTWRITEBYTECODE=1 bash verify.sh
```

To rebuild and rerun the C++17 solver from source:

```bash
bash scripts/run_reproduce.sh
```

## Sources Opened

- E. Wilson-Ewing, *Testing loop quantum cosmology*, C. R. Phys. 18, 207–225 (2017), https://arxiv.org/abs/1612.04551
- I. Agullo, A. Wang, E. Wilson-Ewing, *Loop quantum cosmology: relation between theory and observations* (2023), https://arxiv.org/abs/2301.10215
- B.-F. Li, M. Motaharfar, P. Singh, *Constraining regularization ambiguities in Loop Quantum Cosmology via CMB* (2024), https://arxiv.org/abs/2405.12296
- A. Ashtekar, T. Pawlowski, P. Singh, *Quantum Nature of the Big Bang: Improved dynamics*, Phys. Rev. D 74, 084003 (2006), https://arxiv.org/abs/gr-qc/0607039
- A. Dapor, K. Liegener, *Cosmological Effective Hamiltonian from full Loop Quantum Gravity Dynamics*, Phys. Lett. B 785, 506 (2018), https://arxiv.org/abs/1706.09833
- A. Dapor, K. Liegener, *Cosmological Coherent State Expectation Values in LQG I. Isotropic Kinematics*, Class. Quant. Grav. 35, 135011 (2018), https://arxiv.org/abs/1710.04015
- M. Assanioussi, A. Dapor, K. Liegener, T. Pawłowski, *Emergent de Sitter epoch of the quantum Cosmos*, Phys. Rev. Lett. 121, 081303 (2018), https://arxiv.org/abs/1801.00768
- M. Assanioussi, A. Dapor, K. Liegener, T. Pawlowski, *Emergent de Sitter epoch of the Loop Quantum Cosmos: a detailed analysis*, Phys. Rev. D 100, 084003 (2019), https://arxiv.org/abs/1906.05315
- B.-F. Li, P. Singh, A. Wang, *Towards Cosmological Dynamics from Loop Quantum Gravity*, Phys. Rev. D 97, 084029 (2018), https://arxiv.org/abs/1801.07313
- B.-F. Li, P. Singh, A. Wang, *Qualitative dynamics and inflationary attractors in loop cosmology*, Phys. Rev. D 98, 066016 (2018), https://arxiv.org/abs/1807.05236
- A. Corichi, P. Singh, *Is loop quantization in cosmology unique?*, Phys. Rev. D 78, 024034 (2008), https://arxiv.org/abs/0805.0136
- M. Han, H. Liu, *Loop Quantum Gravity on Dynamical Lattice and Improved Cosmological Effective Dynamics with Inflaton*, Phys. Rev. D 104, 024011 (2021), https://arxiv.org/abs/2101.07659
- K. Giesel, H. Liu, *Dynamically implementing the $\bar\mu$-scheme in cosmological and spherically symmetric models in an extended phase space model*, Universe 9, 176 (2023), https://arxiv.org/abs/2303.18111
- M. Han, H. Liu, D. Qu, F. Vidotto, C. Zhang, *Cosmological Dynamics from Covariant Loop Quantum Gravity with Scalar Matter* (2024), https://arxiv.org/abs/2402.07984
- D. Oriti, L. Sindoni, E. Wilson-Ewing, *Emergent Friedmann dynamics with a quantum bounce from quantum gravity condensates* (2016), https://arxiv.org/abs/1602.05881
- D. Oriti, L. Sindoni, E. Wilson-Ewing, *Bouncing cosmologies from quantum gravity condensates* (2016/17), https://arxiv.org/abs/1602.08271
- E. Alesci, F. Cianfrani, *Quantum Reduced Loop Gravity and the foundation of Loop Quantum Cosmology* (2016), https://arxiv.org/abs/1602.05475
- R. Haunschild, S. E. Hug, M. P. Brändle, L. Bornmann (2017), https://arxiv.org/abs/1710.04031 *(opened only to verify the metadata citation error)*
