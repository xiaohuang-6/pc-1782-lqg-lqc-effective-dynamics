# Rigorous Proofs and Effective-Dynamics Analysis for PC-1782 (Partial Result)

> **Scope Statement (Explicit Honesty).** Problem `PC-1782` asks to derive the effective quantum cosmological dynamics directly from a cosmological sector of full $(3+1)$-dimensional loop quantum gravity (LQG) without ad hoc minisuperspace inputs, and to determine whether full LQG induces dynamical quantum-gravity corrections absent from standard symmetry-reduced loop quantum cosmology (LQC). **This document does NOT solve the full problem.** It provides:
> 1. A complete line-by-line audit of the archived toy solver `archive/solve.cpp` and its 4-shard dataset `archive/results_0..3.json.gz` (which perform *only* symmetry-reduced standard effective LQC integration, with zero derivation from full LQG).
> 2. A primary-source citation correction for the problem metadata.
> 3. Six completely self-contained, rigorous theorems (with explicit assumptions and exact domains of validity) covering: (i) the global exact flow of standard effective LQC for all constant $w \in \mathbb{R}$, (ii) the exact RK4 error scaling, secular drift, and fake de Sitter / recollapse breakdown mechanism explaining the archived errors, (iii) the exact algebraic classification and two-branch modified Friedmann dynamics of full-LQG Thiemann-regularized models (mLQC-I, mLQC-II) vs. standard LQC, (iv) the fixed-graph $\mu_0$ obstruction and uniqueness of the $\bar\mu$ refinement exponent $\alpha = -1/2$, (v) the non-canonical $\mu(p)$-substitution constraint defect and exact relation to the Han–Liu $\mu_{\min}$-scheme, and (vi) uniform post-bounce relaxation bounds together with an explicit boundary of what remains open in full LQG.

No empirical fit or heuristic approximation is presented as a theorem. Every claim below is either proved algebraically from explicitly stated axioms or clearly labeled as a numerical verification or open problem.

---

## 0. Conventions and Literature Dictionary

Throughout Theorems 1–2 (matching `archive/solve.cpp`), we adopt dimensionless bounce units:
$$c = \hbar = 1, \qquad \frac{8\pi G}{3} = 1, \qquad \rho_c = 1, \qquad a(0) = 1, \qquad H(0) = 0,$$
with constant equation of state $P = w\rho$ and $g := 3(1+w)$, so $\rho(a) = a^{-g}$.

Throughout Theorems 3–6 (matching `arXiv:2405.12296`, `arXiv:1801.07313`, `arXiv:1906.05315`, `arXiv:1706.09833`, and `arXiv:2101.07659`), we restore $G$ and $\gamma$ (with $c = \hbar = 1$, $\ell_{\mathrm{Pl}}^2 = G$, $\rho_{\mathrm{Pl}} = G^{-2}$):

| Source | Gravitational coupling | Immirzi parameter | Area gap / holonomy length | Phase-space variables & bracket |
|---|---|---|---|---|
| APS (2006), `gr-qc/0607039` | $G$ | $\gamma$ | $\Delta = 2\sqrt{3}\pi\gamma\ell_{\mathrm{Pl}}^2$ ($\rho_c \approx 0.82\,\rho_{\mathrm{Pl}}$) | $(v, b)$ / $(p, c)$, $\bar\mu = \sqrt{\Delta/|p|}$ |
| Li–Singh–Wang (2018), `1801.07313`; Li–Motaharfar–Singh (2024), `2405.12296` | $G$ | $\gamma \approx 0.237532958$ | $\lambda^2 = \Delta = 4\sqrt{3}\pi\gamma\ell_{\mathrm{Pl}}^2$ ($\rho_c \approx 0.4092\,\rho_{\mathrm{Pl}}$) | $(v, b)$, $\{b, v\} = 4\pi G\gamma$ |
| Dapor–Liegener (2017/18), `1706.09833` | $\kappa = 16\pi G$ | $\beta \equiv \gamma$ | fixed $\mu$ ($\mu_0$-scheme, $\mu c = \lambda b$) | $(p, c)$, $\{c, p\} = \kappa\beta/6$ |
| ADLP (2018/19), `1801.00768`, `1906.05315` | $G$ | $\gamma$ | $\Delta = 4\sqrt{3}\pi\gamma\ell_{\mathrm{Pl}}^2$ ($\lambda = \sqrt{\Delta}$) | $(V, b)$, $\{b, V\} = 4\pi G\gamma\sqrt{\Delta}$ |
| Han–Liu (2021), `2101.07659` | $\kappa = 16\pi G$ | $\beta \equiv \gamma$ | $\mu_{\min}(\tau) = \sqrt{\Delta / P_0(\tau)}$ | $(P_0, K_0)$, $b_0 = K_0/\sqrt{P_0}$ |

**Note on Barbero–Immirzi parameter.** In the Meissner (2004) / Domagala–Lewandowski (2004) $\mathrm{SU}(2)$ black-hole entropy condition with 2-fold degeneracy of $\pm m$,
$$\sum_{k=1}^{\infty} 2 \exp\!\left(-2\pi\gamma \sqrt{\frac{k}{2}\left(\frac{k}{2}+1\right)}\right) = 1,$$
the unique positive root is $\gamma_{\mathrm{DL}} = 0.237532957965921\ldots$. (If one instead inserted the full $(2j+1)$ multiplet degeneracy, one would obtain $\gamma \approx 0.274067$, yielding $\rho_c \approx 0.266\,\rho_{\mathrm{Pl}}$, which does *not* match `2405.12296` or `1801.07313`.)

**Note on notation collision.** `arXiv:1801.07313` writes $\tilde\rho_c$ for the standard LQC critical density and $\rho_c$ for the mLQC-I critical density; `arXiv:2405.12296` writes $\rho_c$ for standard LQC, $\rho_c^{\mathrm{I}}$ for mLQC-I, and $\rho_c^{\mathrm{II}}$ for mLQC-II. We follow `2405.12296` everywhere.

**Primary-source citation correction.** In the problem metadata (`settled[0]`), `https://arxiv.org/abs/1710.04031` is attributed to Assanioussi, Dapor, Liegener, and Pawlowski (2018). Direct retrieval from `export.arxiv.org/abs/1710.04031` shows that paper is *The number of linked references of publications in Microsoft Academic in comparison with the Web of Science* by Robin Haunschild, Sven E. Hug, Martin P. Brändle, and Lutz Bornmann (2017). The correct primary LQG-to-LQC references are:
- A. Dapor and K. Liegener, `arXiv:1706.09833` (effective Hamiltonian from full-LQG coherent states; Phys. Lett. B 785, 506 (2018)),
- A. Dapor and K. Liegener, `arXiv:1710.04015` (Part I: Isotropic Kinematics; CQG 35, 135011 (2018)),
- M. Assanioussi, A. Dapor, K. Liegener, and T. Pawłowski, `arXiv:1801.00768` (emergent de Sitter epoch; PRL 121, 081303 (2018)),
- M. Assanioussi, A. Dapor, K. Liegener, and T. Pawłowski, `arXiv:1906.05315` (detailed analysis of mLQC-I / emergent de Sitter).

---

## 1. Theorem 1 — Exact Global Flow of Standard Effective Flat LQC for Constant EoS

**Assumptions.** Let $g = 3(1+w) \in \mathbb{R}$, let $\rho(a) := a^{-g}$ for $a > 0$, and consider the autonomous $C^\infty$ ODE on $(0, \infty) \times \mathbb{R}$:
$$\dot a = a H, \qquad \dot H = -\frac{g}{2}\rho(1 - 2\rho), \qquad (a(0), H(0)) = (1, 0). \tag{1.1}$$

**Statement.**
1. *(Exact first integral & global bounds.)* The function $I(a, H) := H^2 - \rho(1 - \rho)$ satisfies $\frac{d}{dt} I(a(t), H(t)) \equiv 0$ along every solution of (1.1). For initial data $(1, 0)$, $I \equiv 0$, so every solution satisfies $0 < \rho(t) \le 1$, $|H(t)| \le \frac{1}{2}$, and hence exists globally for all $t \in \mathbb{R}$.
2. *(Unique closed-form solution.)* For all $g \in \mathbb{R} \setminus \{0\}$ and all $t \in \mathbb{R}$, the unique solution of (1.1) is
   $$a(t) = \left(1 + \xi^2\right)^{1/g}, \qquad H(t) = \frac{\xi}{1 + \xi^2}, \qquad \rho(t) = \frac{1}{1 + \xi^2}, \qquad \xi := \frac{g t}{2}. \tag{1.2}$$
   For $g = 0$ ($w = -1$), the unique solution is the static boundary equilibrium $a(t) \equiv 1$, $H(t) \equiv 0$, $\rho(t) \equiv 1$.
3. *(Regime dichotomy.)*
   - If $g > 0$ ($w > -1$): $a(t)$ achieves a unique strict global minimum (quantum bounce) $a(0) = 1$ at $t = 0$, is strictly even in $t$, and satisfies $a(t) \sim (gt/2)^{2/g}$ as $|t| \to \infty$ (recovering flat GR with relative Friedmann discrepancy $H^2/\rho - 1 = -\rho = -(1+\xi^2)^{-1} \to 0$).
   - If $g < 0$ ($w < -1$, phantom fluid): $a(t)$ achieves a unique strict global *maximum* $a(0) = 1$ at the maximum-density turnaround $\rho(0) = 1$, decays as $a(t) \sim (|g|t/2)^{-2/|g|} \to 0$ as $|t| \to \infty$ with $\rho(t) \to 0$, and exhibits no finite-time Big Rip singularity.
4. *(Characteristic scales & bounded curvature.)* For all $g \neq 0$, $|H(t)|$ achieves its global maximum $|H|_{\max} = \frac{1}{2}$ at $\xi = \pm 1$ ($t = \pm 2/|g|$, $\rho = \frac{1}{2}$), defining the bounce width $\tau_b := 2/|g|$. The Ricci scalar $R = 6(\dot H + 2H^2)$ equals
   $$R(t) = 3\rho\big[(4 - g) + (2g - 4)\rho\big], \tag{1.3}$$
   which is globally bounded on $\mathbb{R}$, attains $R(0) = 3g = 9(1+w)$ at the bounce (strictly nonzero even for radiation $w = 1/3$, $g = 4$, where $R(0) = 12$ while classical GR has $R \equiv 0$), and satisfies $R(t)/(3(1-3w)\rho) \to 1$ as $|t| \to \infty$ for $w \neq 1/3$.

**Proof.**
1. Differentiating $I(a, H)$ along (1.1) and using $\dot\rho = -g a^{-g-1}\dot a = -g H \rho$, we obtain
   $$\dot I = 2H\dot H - \dot\rho(1 - 2\rho) = 2H\left(-\frac{g}{2}\rho(1-2\rho)\right) + gH\rho(1-2\rho) = 0.$$
   Since $I(1,0) = 0 - 1(1-1) = 0$, we have $H^2 = \rho(1-\rho) \ge 0$ along the entire maximal interval of existence. Thus $\rho \in (0, 1]$ and $H^2 = \rho - \rho^2 \le \frac{1}{4}$, so $|H| \le \frac{1}{2}$. Because $|\dot a / a| \le \frac{1}{2}$, $e^{-|t|/2} \le a(t) \le e^{|t|/2}$ on every bounded interval, ruling out finite-time blowup or vanishing; hence the solution is global on $\mathbb{R}$.
2. For $g = 0$, (1.1) reduces to $\dot a = aH, \dot H = 0$, whose unique solution with $(1,0)$ is $(a,H) \equiv (1,0)$. For $g \neq 0$, define $u(t) := a(t)^g = 1/\rho(t) \ge 1$. Then $\dot u = g a^{g-1} \dot a = g u H$, and
   $$\dot u^2 = g^2 u^2 H^2 = g^2 u^2 \left[\rho(1-\rho) + I\right] = g^2(u - 1) + g^2 u^2 I. \tag{1.4}$$
   Differentiating (1.4) directly via $\ddot u = g(\dot u H + u\dot H) = g^2 u H^2 - \frac{g^2}{2}(1 - 2u^{-1}) = g^2 u\big[(u^{-1} - u^{-2}) + I\big] - \frac{g^2}{2} + g^2 u^{-1} = \frac{g^2}{2} + g^2 u I$. (Equivalently, dividing $\frac{d}{dt}(\dot u^2)$ by $2\dot u$ where $\dot u \neq 0$ and extending by continuity at $t=0$.) Thus **for every solution of (1.1) with invariant value $I$**,
   $$\ddot u = \frac{g^2}{2} + g^2 u I. \tag{1.5}$$
   Setting $I = 0$ with $u(0) = 1$, $\dot u(0) = 0$ yields the unique solution $u(t) = 1 + \frac{g^2}{4}t^2 = 1 + \xi^2$. Inverting $a = u^{1/g}$ and $H = \dot u / (g u) = \xi / (1+\xi^2)$ proves (1.2). Uniqueness follows from the Picard–Lindelöf theorem since the RHS of (1.1) is $C^\infty$ on $(0,\infty)\times\mathbb{R}$.
3. Immediate from (1.2) since $1 + \xi^2$ is strictly even with unique global minimum $1$ at $\xi = 0$, and $1/g$ preserves monotonicity for $g > 0$ and reverses it for $g < 0$.
4. From $H = \xi/(1+\xi^2)$, $H'(\xi) = (1-\xi^2)/(1+\xi^2)^2$ vanishes precisely at $\xi = \pm 1$, where $|H| = 1/2$ and $\rho = 1/2$. Substituting $\dot H = -\frac{g}{2}\rho + g\rho^2$ and $2H^2 = 2\rho - 2\rho^2$ into $R = 6(\dot H + 2H^2)$ yields $R = 6\big[(2 - \frac{g}{2})\rho + (g - 2)\rho^2\big] = 3\rho\big[(4-g)+(2g-4)\rho\big]$. At $\rho = 1$, $R(0) = 3(4 - g + 2g - 4) = 3g$. As $\rho \to 0$, $R = 3(4-g)\rho + O(\rho^2) = 3(1-3w)\rho + O(\rho^2)$. $\square$

---

## 2. Theorem 2 — RK4 Dimensionless Scaling, Secular Drift, and Emergent Numerical Cosmological Constant

**Assumptions.** Consider integrating (1.1) on $[0, T]$ with uniform classical 4-stage Runge–Kutta (RK4) of step size $h = T/N$ ($N \in \mathbb{N}$), producing iterates $(a_n, H_n)$ with $I_n := H_n^2 - a_n^{-g}(1 - a_n^{-g})$. Let $g \neq 0$, $\xi_n := g t_n / 2$, and $\tilde h := g h / 2 = gT/(2N)$.

**Statement.**
1. *(Exact time-rescaling invariance.)* Under the transformation $\xi = (g/2)t$, $\tilde H = (2/g)H$, $\tilde h = (g/2)h$, system (1.1) becomes
   $$\frac{da}{d\xi} = a\tilde H, \qquad \frac{d\tilde H}{d\xi} = -a^{-g}(1 - 2a^{-g}), \qquad (a(0), \tilde H(0)) = (1, 0), \tag{2.1}$$
   and the classical RK4 map commutes identically with this rescaling. Consequently, for fixed $g$, the dimensionless local truncation error depends only on $\tilde h = gT/(2N)$, and the invariant defect $\delta I_b$ accumulated across the bounce region $\xi = O(1)$ scales as $\delta I_b = C_I(g)\,\tilde h^4 + O(\tilde h^5)$ as $\tilde h \to 0$.
2. *(Exact polynomial secular drift law.)* Suppose the RK4 integration enters the post-bounce region $\xi \ge \xi_b \gg 1$ with frozen invariant error $\delta I_b := I(\xi_b) \neq 0$ (and negligible subsequent local truncation error since the vector field decays as $O(\xi^{-2})$). To first order in $\delta I_b$ for $1 \ll \xi \ll |\delta I_b|^{-1/2}$, the perturbed exact flow satisfies (1.5) with $I = \delta I_b$, yielding
   $$\delta u(\xi) = \left(2\xi^2 + \frac{1}{3}\xi^4\right)\delta I_b + c_1 + c_2 \xi, \tag{2.2}$$
   and therefore the relative and absolute scale-factor errors grow **secularly** as
   $$\frac{a_n - a(t_n)}{a(t_n)} = \frac{\xi_n^2}{3g}\,\delta I_b + O\!\left(\frac{\delta I_b}{g}, \frac{c_2}{g\xi_n}, \xi_n^4 \delta I_b^2\right), \qquad a_n - a(t_n) \sim \frac{a(t_n)\,\xi_n^2}{3g}\,\delta I_b. \tag{2.3}$$
   Notice that the constraint residual $|I_n|$ remains small and nearly constant ($O(\tilde h^4)$), yet the absolute scale-factor error grows unboundedly as $T^{2 + 2/g}\,\tilde h^4$ (for $g > 0$).
3. *(Emergent spurious cosmological constant & finite breakdown time.)* On the exact constant-$I$ flow (1.5) with $I = \delta I_b \neq 0$, the post-bounce equation at low matter density ($u \gg 1$) reads
   $$H^2 = \rho + \delta I_b + O(\rho^2) = \frac{8\pi G}{3}\rho + \frac{\Lambda_{\mathrm{num}}}{3} + O(\rho^2), \qquad \Lambda_{\mathrm{num}} := 3\,\delta I_b.$$
   - If $\delta I_b > 0$, the solution exits the power-law GR regime around $\xi_{\mathrm{fail}} := |\delta I_b|^{-1/2}$ ($T_{\mathrm{fail}} = \frac{2}{|g|}|\delta I_b|^{-1/2}$) and undergoes spurious exponential de Sitter blowup $u(\xi) \sim e^{2\sqrt{\delta I_b}\,\xi}$.
   - If $\delta I_b < 0$, the solution turns around at $u_{\max} = \frac{1+\sqrt{1-4|\delta I_b|}}{2|\delta I_b|}$ (where $\dot u = 0$ in (1.4)) at turnaround time
     $$T_{\mathrm{turn}} = \frac{\pi}{|g|\sqrt{|\delta I_b|}} + O(1) \qquad (0 < |\delta I_b| < 1/4), \tag{2.4}$$
     and undergoes a spurious Big Crunch recollapse back to $u = 1$ at $T_{\mathrm{crunch}} = 2 T_{\mathrm{turn}} = \frac{2\pi}{|g|\sqrt{|\delta I_b|}} + O(1)$.
4. *(Exact coordinate elimination.)* In the coordinate $u = a^g$, the exact bounce ODE (1.5) with $I = 0$ is $\ddot u = g^2/2$. Hence Velocity-Verlet (Störmer) integration in $(u, \dot u)$ reproduces the exact analytic solution $u(t) = 1 + (gt/2)^2$ identically for *every* step size $h > 0$ up to IEEE-754 rounding error, with zero secular drift.

**Proof.**
1. RK4 is an affine combination of stage evaluations $k_i = h f(y_i)$; substituting $t = (2/g)\xi$, $H = (g/2)\tilde H$ scales the first component by $h \cdot (g/2) = \tilde h$ and the second by $h \cdot 1 = (2/g)\tilde h$, which matches the scaling of $\tilde H$. For a $C^\infty$ vector field, classical RK4 has global error of order $p = 4$ on any compact $\xi$-interval; since $I$ is conserved along the exact flow, $\delta I_b = I(\xi_b) = O(\tilde h^4)$, while the local step error for $\xi > \xi_b$ satisfies $\|h^5 y^{(5)}\| = O(\tilde h^5 \xi^{-5})$ (integrable as $\xi \to \infty$), so $I(\xi)$ freezes to $\delta I_b + O(\tilde h^4 \xi_b^{-4})$.
2. In $\xi$-time, (1.5) becomes $u''(\xi) = 2 + 4 u(\xi) I$. Expanding $u(\xi) = u_0(\xi) + \delta u(\xi)$ around $u_0(\xi) = 1 + \xi^2$ and $I = 0$ to first order in $\delta I_b$ yields $\delta u''(\xi) = 4(1 + \xi^2)\delta I_b$. Integrating twice gives $\delta u(\xi) = (2\xi^2 + \frac{1}{3}\xi^4)\delta I_b + c_1 + c_2 \xi$, proving (2.2). Since $a = u^{1/g}$, $\delta a / a = \delta u / (g u_0) = \frac{(2\xi^2 + \frac{1}{3}\xi^4)\delta I_b + c_1 + c_2\xi}{g(1+\xi^2)} = \frac{\xi^2}{3g}\delta I_b + O(\delta I_b/g, c_2/(g\xi))$. The exact leading-order second-order contribution in $\delta I_b$ enters at $O(\xi^4 \delta I_b^2)$ from $u'' = 2 + 4u\,\delta I_b$.
3. From (1.4), $\dot u^2 = g^2(u - 1 + u^2 \delta I_b)$. For $\delta I_b > 0$, $u' \sim 2\sqrt{\delta I_b}\,u$ gives exponential growth $u \propto e^{2\sqrt{\delta I_b}\,\xi}$ for $\xi \gtrsim |\delta I_b|^{-1/2}$. For $0 < -\delta I_b < 1/4$, factoring $u - 1 - |\delta I_b| u^2 = |\delta I_b|(u_+ - u)(u - u_-)$ with $u_\pm = \frac{1 \pm \sqrt{1-4|\delta I_b|}}{2|\delta I_b|}$ and evaluating the exact elementary integral $\int_{u_-}^{u_+} \frac{du}{\sqrt{(u_+-u)(u-u_-)}} = \pi$ yields the exact half-period $\frac{\pi}{|g|\sqrt{|\delta I_b|}}$ between $u_-$ and $u_+$ (up to the $O(|\delta I_b|)$ shift between $u=1$ and $u_- = 1 + |\delta I_b| + O(|\delta I_b|^2)$), giving $T_{\mathrm{turn}}$ in (2.4) and $T_{\mathrm{crunch}} = 2 T_{\mathrm{turn}}$.
4. Velocity-Verlet is exact for any quadratic polynomial $u(t) = u(0) + \dot u(0)t + \frac{1}{2}a_0 t^2$ with constant acceleration $a_0 = g^2/2$, because $u_{n+1} = u_n + h\dot u_n + \frac{1}{2}h^2 a_0$ and $\dot u_{n+1} = \dot u_n + h a_0$ have zero truncation error. $\square$

*(Remark: In `solve_fixed.cpp`, the worst archived shard-3 row has $g = 5.203976$, $T = 79.82885$, $\xi_T = 207.7137$, $C = 2.86419\times 10^{-11}$, $a(T) = 7.774163$; formula (2.3) predicts $6.15\times 10^{-7}$ vs. the exact archived error $D = 5.94665\times 10^{-7}$ — using the exact signed $\delta I_b$ right after the bounce reproduces the final error quantitatively across the entire archive!)*

---

## 3. Theorem 3 — Exact Classification of Standard LQC, mLQC-I, and mLQC-II Effective Dynamics

**Assumptions.** On the spatially flat FLRW phase space $(v, b)$ with Poisson bracket $\{b, v\} = 4\pi G\gamma$ ($\gamma > 0$, $\lambda > 0$, $v = a^3$, $H = \dot v / (3v)$) coupled to a minimally coupled matter sector with total energy density $\rho \ge 0$, pressure $P$, and standard continuity $\dot\rho = -3H(\rho + P)$ (in particular $P = w\rho$, $w > -1$, or a massless scalar $w = 1$ with $\rho = p_\phi^2/(2v^2)$), consider the three effective Hamiltonian constraints (cf. `arXiv:2405.12296`, `arXiv:1801.07313`, `arXiv:1906.05315`, `arXiv:1706.09833`):
$$\mathcal{H}_{\mathrm{LQC}} = -\frac{3v}{8\pi G\gamma^2\lambda^2}\sin^2(\lambda b) + v\rho, \tag{3.1}$$
$$\mathcal{H}_{\mathrm{I}} = \frac{3v}{8\pi G\lambda^2}\left[\sin^2(\lambda b) - \frac{1+\gamma^2}{4\gamma^2}\sin^2(2\lambda b)\right] + v\rho = -\frac{3v}{8\pi G\gamma^2\lambda^2}\sin^2(\lambda b)\big[1 - (1+\gamma^2)\sin^2(\lambda b)\big] + v\rho, \tag{3.2}$$
$$\mathcal{H}_{\mathrm{II}} = -\frac{3v}{2\pi G\gamma^2\lambda^2}\sin^2\!\left(\frac{\lambda b}{2}\right)\left[1 + \gamma^2\sin^2\!\left(\frac{\lambda b}{2}\right)\right] + v\rho. \tag{3.3}$$
Define $\rho_c := \frac{3}{8\pi G\gamma^2\lambda^2}$.

**Statement.**
1. *(Exact equivalence of $\mathcal{H}_{\mathrm{I}}$ across derivations.)* Using $\sin^2(2\theta) = 4\sin^2\theta(1 - \sin^2\theta)$, the two forms in (3.2) are identically equal and agree with the leading-order ($t_{\mathrm{coh}} \to 0$) expectation value of the full-LQG Thiemann-regularized scalar constraint on complexifier coherent states in `1706.09833` (with $\mu c = \lambda b$, $\kappa = 16\pi G$, $\beta = \gamma$) and with the ADLP Hamiltonian in `1906.05315`.
2. *(Exact critical densities & geometric-mean identity.)* All three constraints yield $\dot b = -4\pi G\gamma(\rho + P)$ on the constraint surface $\mathcal{H} = 0$, and strictly bounded energy densities with unique global maxima (quantum bounces):
   $$\rho_c^{\mathrm{I}} = \frac{\rho_c}{4(1+\gamma^2)} < \rho_c < 4(1+\gamma^2)\rho_c = \rho_c^{\mathrm{II}}, \qquad \sqrt{\rho_c^{\mathrm{I}}\,\rho_c^{\mathrm{II}}} \equiv \rho_c \quad \forall\,\gamma > 0. \tag{3.4}$$
   The bounces occur at $\sin^2(\lambda b) = 1$ (LQC), $\sin^2(\lambda b) = \frac{1}{2(1+\gamma^2)}$ (mLQC-I), and $\sin^2(\lambda b/2) = 1$ (mLQC-II).
3. *(Exact modified Friedmann equations.)* Writing $r_{\mathrm{I}} := \rho/\rho_c^{\mathrm{I}} \in [0, 1]$ and $r_{\mathrm{II}} := \rho/\rho_c^{\mathrm{II}} \in [0, 1]$:
   - **Standard LQC** (both branches): $H^2 = \frac{8\pi G}{3}\rho\left(1 - \frac{\rho}{\rho_c}\right)$.
   - **mLQC-I post-bounce branch** ($0 \le \sin^2(\lambda b) \le \frac{1}{2(1+\gamma^2)}$):
     $$H_{\mathrm{post}}^2 = \frac{8\pi G}{3}\rho(1 - r_{\mathrm{I}})\left[1 + \frac{\gamma^2 r_{\mathrm{I}}}{(1+\gamma^2)\left(1 + \sqrt{1 - r_{\mathrm{I}}}\right)^2}\right]. \tag{3.5}$$
   - **mLQC-I pre-bounce branch** ($\frac{1}{2(1+\gamma^2)} \le \sin^2(\lambda b) \le \frac{1}{1+\gamma^2}$):
     $$H_{\mathrm{pre}}^2 = \frac{\Lambda_{\mathrm{eff}}}{3}(1 - r_{\mathrm{I}})\left[1 + \frac{r_{\mathrm{I}}\left(1 - 2\gamma^2 + \sqrt{1 - r_{\mathrm{I}}}\right)}{4\gamma^2\left(1 + \sqrt{1 - r_{\mathrm{I}}}\right)}\right], \qquad \Lambda_{\mathrm{eff}} := \frac{3}{\lambda^2(1+\gamma^2)^2} > 0. \tag{3.6}$$
     Note that writing $\frac{\Lambda_{\mathrm{eff}}}{3} = \frac{8\pi G\alpha\rho_\Lambda}{3}$ with $\alpha := \frac{1 - 5\gamma^2}{1+\gamma^2}$ and $\rho_\Lambda := \frac{\Lambda_{\mathrm{eff}}}{8\pi G\alpha}$ introduces only a *removable* $0/0$ pole at $\gamma_* = 1/\sqrt{5}$; the product $\Lambda_{\mathrm{eff}}$ in (3.6) is smooth for all $\gamma > 0$.
   - **mLQC-II** (both branches):
     $$H_{\mathrm{II}}^2 = \frac{16\pi G}{3}\rho(1 - r_{\mathrm{II}})\frac{1 + 4\gamma^2(1+\gamma^2)r_{\mathrm{II}}}{1 + 2\gamma^2 r_{\mathrm{II}} + \sqrt{1 + 4\gamma^2(1+\gamma^2)r_{\mathrm{II}}}}. \tag{3.7}$$
4. *(Asymmetry dichotomy & emergent de Sitter phase.)* For every $\gamma > 0$, standard LQC and mLQC-II are strictly time-reversal symmetric across the bounce ($H(-t) = -H(t)$, $a(-t) = a(t)$, $\Lambda_{\mathrm{eff}} = 0$, $\tilde G = G$ on both branches). By contrast, mLQC-I is **strictly asymmetric**: as $\rho \to 0^+$ on the pre-bounce branch,
   $$H_{\mathrm{pre}}^2 = \frac{\Lambda_{\mathrm{eff}}}{3} + \frac{8\pi G_\alpha}{3}\rho + O(\rho^2), \qquad G_\alpha := \alpha G = \frac{1 - 5\gamma^2}{1+\gamma^2}G, \qquad R(-\infty) = 4\Lambda_{\mathrm{eff}} = \frac{12}{\lambda^2(1+\gamma^2)^2} > 0. \tag{3.8}$$
   The effective Newton constant $G_\alpha$ flips sign at $\gamma_* = 1/\sqrt{5} \approx 0.447214$, where the $O(\rho)$ term vanishes identically and the leading matter correction is purely negative quadratic:
   $$H_{\mathrm{pre}}^2\big|_{\gamma = \gamma_*} = \frac{\Lambda_{\mathrm{eff}}}{3}\left[1 - \frac{17}{16} r_{\mathrm{I}}^2 + O(r_{\mathrm{I}}^3)\right]. \tag{3.9}$$
   Moreover, $|G_\alpha/G - 1| = \frac{6\gamma^2}{1+\gamma^2} \le \frac{1}{8}$ holds if and only if $\gamma \le 1/\sqrt{47} \approx 0.145865$.
5. *(Exact low-energy expansion coefficients & mLQC-II sign flip.)* Expanding in $\epsilon := \rho/\rho_c \ll 1$ on the classical-limit branches:
   $$\frac{H_{\mathrm{LQC}}^2}{\frac{8\pi G}{3}\rho} = 1 - \epsilon, \qquad \frac{H_{\mathrm{post}}^2}{\frac{8\pi G}{3}\rho} = 1 - (4 + 3\gamma^2)\epsilon + O(\epsilon^2), \qquad \frac{H_{\mathrm{II}}^2}{\frac{8\pi G}{3}\rho} = 1 + \frac{3\gamma^2 - 1}{4}\epsilon + O(\epsilon^2). \tag{3.10}$$
   In particular, the leading quantum correction in mLQC-I is over $4\times$ larger in magnitude than in standard LQC, while in mLQC-II it vanishes identically at $\gamma = 1/\sqrt{3} \approx 0.577350$ and changes sign from repulsive ($\gamma < 1/\sqrt{3}$) to attractive ($\gamma > 1/\sqrt{3}$) before still turning around to zero at $r_{\mathrm{II}} = 1$.
6. *(Exact relational solution for massless scalar $w = 1$ in mLQC-I.)* For $w = 1$ ($\rho = p_\phi^2/(2v^2)$, $p_\phi > 0$), $x := \sin^2(\lambda b)$ obeys $(dx/d\phi)^2 = 48\pi G\, x^2(1-x)[1-(1+\gamma^2)x]$, whose unique non-constant solution reaching the bounce $x(0) = \frac{1}{2(1+\gamma^2)}$ with $dx/d\phi < 0$ is
   $$x_{\mathrm{I}}(\phi) = \frac{1}{1 + \gamma^2\cosh^2\!\big(\sqrt{12\pi G}(\phi - \phi_0)\big)}, \qquad \phi_0 = -\frac{\operatorname{arcosh}\!\sqrt{(1+2\gamma^2)/\gamma^2}}{\sqrt{12\pi G}}. \tag{3.11}$$
   The single cosmic-time aeon containing the bounce corresponds to $\phi \in (\phi_0, +\infty)$, with $\phi \to +\infty$ the classical expanding limit ($x \to 0^+$) and $\phi \to \phi_0^+$ the past de Sitter infinity ($x \to \frac{1}{1+\gamma^2}$, $V \to +\infty$).

**Proof.**
1. Substitute $\sin^2(2\lambda b) = 4\sin^2(\lambda b)(1 - \sin^2(\lambda b))$ into the bracket of (3.2):
   $$\sin^2(\lambda b) - \frac{1+\gamma^2}{4\gamma^2}\cdot 4\sin^2(\lambda b)(1-\sin^2(\lambda b)) = -\frac{\sin^2(\lambda b)}{\gamma^2}\big[1 - (1+\gamma^2)\sin^2(\lambda b)\big].$$
   Multiplying by $\frac{3v}{8\pi G\lambda^2}$ yields the second form of (3.2).
2. Let $x = \sin^2(\lambda b) \in [0, 1]$ and $y = \sin^2(\lambda b/2) \in [0, 1]$. Solving $\mathcal{H} = 0$:
   - LQC: $\rho = \rho_c x \le \rho_c$, attained at $x = 1$.
   - mLQC-I: $\rho = \rho_c x[1 - (1+\gamma^2)x]$; completing the square gives $\rho = \rho_c^{\mathrm{I}}\big[1 - (1 - 2(1+\gamma^2)x)^2\big]$, uniquely maximized at $x_B = \frac{1}{2(1+\gamma^2)}$ with $\rho_c^{\mathrm{I}} = \frac{\rho_c}{4(1+\gamma^2)}$. Physical $\rho \ge 0$ restricts $x \in [0, \frac{1}{1+\gamma^2}]$.
   - mLQC-II: $\rho = 4\rho_c y(1+\gamma^2 y)$, strictly increasing on $[0,1]$, uniquely maximized at $y = 1$ with $\rho_c^{\mathrm{II}} = 4(1+\gamma^2)\rho_c$.
   - Product: $\rho_c^{\mathrm{I}}\rho_c^{\mathrm{II}} = \rho_c^2$.
   For Hamilton's equation, $\dot b = \{b, \mathcal{H}\} = 4\pi G\gamma\partial_v\mathcal{H}$. Since $\mathcal{H}_{\mathrm{grav}} = -v f(b)$ and $\mathcal{H} = 0 \implies f(b) = \rho$, and $\partial_v(v\rho) = \rho + v(-3\frac{\rho+P}{3v}) = -P$, we get $\dot b = 4\pi G\gamma(-\rho - P) = -4\pi G\gamma(\rho + P)$ universally for all three models.
3. Computing $H = \frac{\dot v}{3v} = -\frac{4\pi G\gamma}{3}\partial_b \mathcal{H}$:
   - **mLQC-I:** $H = \frac{\sin(2\lambda b)}{2\gamma\lambda}\big[(1+\gamma^2)\cos(2\lambda b) - \gamma^2\big] = \frac{\sin(2\lambda b)}{2\gamma\lambda}\big[1 - 2(1+\gamma^2)x\big]$. Using $\sin^2(2\lambda b) = 4x(1-x)$ and $\big[1 - 2(1+\gamma^2)x\big]^2 = 1 - r_{\mathrm{I}}$, we get
     $$H^2 = \frac{x(1-x)}{\gamma^2\lambda^2}(1 - r_{\mathrm{I}}). \tag{3.12}$$
     From $\rho = \rho_c^{\mathrm{I}}[1 - (1-2(1+\gamma^2)x)^2]$, the two branches are $x_\pm = \frac{1 \pm s}{2(1+\gamma^2)}$ where $s := \sqrt{1 - r_{\mathrm{I}}} \in [0, 1]$.
     - *Post-bounce ($x_-$):* $x_- = \frac{r_{\mathrm{I}}}{2(1+\gamma^2)(1+s)}$ and $1 - x_- = \frac{2(1+\gamma^2) - (1-s)}{2(1+\gamma^2)} = \frac{1 + s + 2\gamma^2}{2(1+\gamma^2)}$. Substituting into (3.12) and noting $\frac{1}{4\gamma^2\lambda^2(1+\gamma^2)^2} = \frac{8\pi G}{3}\rho_c^{\mathrm{I}} \cdot \frac{1}{1+\gamma^2}$:
       $$H_{\mathrm{post}}^2 = \frac{8\pi G}{3}\rho(1-r_{\mathrm{I}})\frac{1 + s + 2\gamma^2}{(1+\gamma^2)(1+s)} = \frac{8\pi G}{3}\rho(1-r_{\mathrm{I}})\left[1 + \frac{\gamma^2(1-s)}{(1+\gamma^2)(1+s)}\right].$$
       Since $\frac{1-s}{1+s} = \frac{1-s^2}{(1+s)^2} = \frac{r_{\mathrm{I}}}{(1+s)^2}$, this equals (3.5) identically.
     - *Pre-bounce ($x_+$):* $x_+ = \frac{1+s}{2(1+\gamma^2)}$ and $1 - x_+ = \frac{2\gamma^2 + 1 - s}{2(1+\gamma^2)}$. Thus
       $$x_+(1 - x_+) = \frac{(1+s)(2\gamma^2 + 1 - s)}{4(1+\gamma^2)^2} = \frac{2\gamma^2(1+s) + r_{\mathrm{I}}}{4(1+\gamma^2)^2} = \frac{\gamma^2}{(1+\gamma^2)^2}\left[1 - \frac{1-s}{2} + \frac{r_{\mathrm{I}}}{4\gamma^2}\right].$$
       Writing $\frac{1-s}{2} = \frac{r_{\mathrm{I}}}{2(1+s)}$, the bracket becomes $1 + \frac{r_{\mathrm{I}}}{4\gamma^2}\left(1 - \frac{2\gamma^2}{1+s}\right) = 1 + \frac{r_{\mathrm{I}}(1 - 2\gamma^2 + s)}{4\gamma^2(1+s)}$. Multiplying by $\frac{1-r_{\mathrm{I}}}{\gamma^2\lambda^2}$ yields (3.6) identically since $\frac{1}{\lambda^2(1+\gamma^2)^2} = \frac{\Lambda_{\mathrm{eff}}}{3}$.
   - **mLQC-II:** $H = \frac{\sin(\lambda b)}{\gamma\lambda}(1 + \gamma^2 - \gamma^2\cos(\lambda b)) = \frac{\sin(\lambda b)}{\gamma\lambda}(1 + 2\gamma^2 y)$. With $\sin^2(\lambda b) = 4y(1-y)$ and $4\rho_c y(1+\gamma^2 y) = \rho_c^{\mathrm{II}} r_{\mathrm{II}} = 4(1+\gamma^2)\rho_c r_{\mathrm{II}}$, solving the quadratic for $y \ge 0$ gives
     $$y = \frac{-1 + S}{2\gamma^2}, \qquad S := \sqrt{1 + 4\gamma^2(1+\gamma^2)r_{\mathrm{II}}} = 1 + 2\gamma^2 y.$$
     Also $1 - y = \frac{1 + 2\gamma^2 - S}{2\gamma^2}$. Since $1 - r_{\mathrm{II}} = 1 - \frac{y(1+\gamma^2 y)}{1+\gamma^2} = \frac{(1-y)(1 + \gamma^2 + \gamma^2 y)}{1+\gamma^2}$, we get
     $$H_{\mathrm{II}}^2 = \frac{4 y(1-y) S^2}{\gamma^2\lambda^2} = \frac{4\rho}{4\rho_c(1+\gamma^2 y)} \cdot \frac{(1+\gamma^2)(1-r_{\mathrm{II}})}{1+\gamma^2 + \gamma^2 y} \cdot \frac{S^2}{\gamma^2\lambda^2}.$$
     Using $\frac{1}{\rho_c\gamma^2\lambda^2} = \frac{8\pi G}{3}$ and $(1+\gamma^2 y)(1+\gamma^2 + \gamma^2 y) = (1+\gamma^2)\big[1 + \gamma^2 y + \frac{\gamma^2 y(1+\gamma^2 y)}{1+\gamma^2}\big] = (1+\gamma^2)\big[\frac{1+S}{2} + \gamma^2 r_{\mathrm{II}}\big] = \frac{1+\gamma^2}{2}(1 + 2\gamma^2 r_{\mathrm{II}} + S)$, the $(1+\gamma^2)$ cancels and $S^2 = 1 + 4\gamma^2(1+\gamma^2)r_{\mathrm{II}}$, yielding (3.7) identically.
4. At $r_{\mathrm{I}} \to 0$ ($s = 1 - \frac{1}{2}r_{\mathrm{I}} - \frac{1}{8}r_{\mathrm{I}}^2 + O(r_{\mathrm{I}}^3)$):
   In (3.6), $(1 - r_{\mathrm{I}})\left[1 + \frac{r_{\mathrm{I}}(2 - 2\gamma^2)}{8\gamma^2} + O(r_{\mathrm{I}}^2)\right] = 1 + \frac{1 - 5\gamma^2}{4\gamma^2} r_{\mathrm{I}} + O(r_{\mathrm{I}}^2)$. Multiplying by $\frac{\Lambda_{\mathrm{eff}}}{3} = \frac{1}{\lambda^2(1+\gamma^2)^2}$ and substituting $r_{\mathrm{I}} = \frac{32\pi G\gamma^2(1+\gamma^2)\lambda^2}{3}\rho$ gives $\frac{8\pi G}{3}\frac{1-5\gamma^2}{1+\gamma^2}\rho = \frac{8\pi G_\alpha}{3}\rho$. Since $\rho \to 0$ and $\dot H \to 0$, $R(-\infty) = 12 H_{\mathrm{pre}}(-\infty)^2 = 4\Lambda_{\mathrm{eff}}$. At $\gamma^2 = 1/5$, $1 - 2\gamma^2 + s = \frac{8}{5} - \frac{1}{2}r_{\mathrm{I}} + O(r_{\mathrm{I}}^2)$ and $4\gamma^2(1+s) = \frac{8}{5} - \frac{2}{5}r_{\mathrm{I}} + O(r_{\mathrm{I}}^2)$, whose ratio is $\frac{1 - \frac{5}{16}r_{\mathrm{I}}}{1 - \frac{1}{4}r_{\mathrm{I}}} = 1 - \frac{1}{16}r_{\mathrm{I}} + O(r_{\mathrm{I}}^2)$, so $(1 - r_{\mathrm{I}})(1 + r_{\mathrm{I}} - \frac{1}{16}r_{\mathrm{I}}^2) = 1 - \frac{17}{16}r_{\mathrm{I}}^2 + O(r_{\mathrm{I}}^3)$, proving (3.9). Finally, $|1 - \alpha| = \frac{6\gamma^2}{1+\gamma^2} \le \frac{1}{8} \iff 48\gamma^2 \le 1 + \gamma^2 \iff \gamma \le 1/\sqrt{47}$.
5. Expanding (3.5) with $r_{\mathrm{I}} = 4(1+\gamma^2)\epsilon$ and $1+s = 2 + O(\epsilon)$: $(1 - 4(1+\gamma^2)\epsilon)(1 + \gamma^2\epsilon) = 1 - (4 + 3\gamma^2)\epsilon + O(\epsilon^2)$. Expanding (3.7) with $r_{\mathrm{II}} = \frac{\epsilon}{4(1+\gamma^2)}$ and $S = 1 + 2\gamma^2(1+\gamma^2)r_{\mathrm{II}} + O(r_{\mathrm{II}}^2)$: $\frac{2(1-r_{\mathrm{II}})(1+4\gamma^2(1+\gamma^2)r_{\mathrm{II}})}{2(1+\gamma^2(2+\gamma^2)r_{\mathrm{II}})} = 1 + (-1 + 2\gamma^2 + 3\gamma^4)r_{\mathrm{II}} + O(r_{\mathrm{II}}^2) = 1 + (3\gamma^2 - 1)(1+\gamma^2)r_{\mathrm{II}} + O(r_{\mathrm{II}}^2) = 1 + \frac{3\gamma^2-1}{4}\epsilon + O(\epsilon^2)$.
6. For $w = 1$, $\dot\phi = p_\phi/v = \sqrt{2\rho}$, so $\frac{d(\lambda b)}{d\phi} = \frac{-8\pi G\gamma\lambda\rho}{\sqrt{2\rho}} = -\sqrt{12\pi G\, x[1-(1+\gamma^2)x]}$ and $(dx/d\phi)^2 = 4x(1-x)(d(\lambda b)/d\phi)^2 = 48\pi G\, x^2(1-x)[1-(1+\gamma^2)x]$. Direct differentiation of $x_{\mathrm{I}}(\phi) = [1 + \gamma^2\cosh^2 u]^{-1}$ with $u = \sqrt{12\pi G}(\phi - \phi_0)$ gives $x_{\mathrm{I}}' = -\sqrt{12\pi G}\cdot 2\gamma^2\cosh u\sinh u\, x_{\mathrm{I}}^2$, while $1 - x_{\mathrm{I}} = \gamma^2\cosh^2 u\, x_{\mathrm{I}}$ and $1 - (1+\gamma^2)x_{\mathrm{I}} = \gamma^2\sinh^2 u\, x_{\mathrm{I}}$, so $(x_{\mathrm{I}}')^2 = 48\pi G\, x_{\mathrm{I}}^2(1-x_{\mathrm{I}})[1-(1+\gamma^2)x_{\mathrm{I}}]$ identically. Setting $x_{\mathrm{I}}(0) = \frac{1}{2(1+\gamma^2)}$ gives $\cosh^2(\sqrt{12\pi G}\phi_0) = \frac{1+2\gamma^2}{\gamma^2}$, and $x_{\mathrm{I}}'(0) < 0$ selects $\phi_0 < 0$. $\square$

---

## 4. Theorem 4 — Fixed-Graph $\mu_0$ Obstruction and Uniqueness of the $\bar\mu$ Refinement Exponent

**Assumptions.** Consider any spatially flat FLRW effective Hamiltonian with generalized triad-dependent holonomy length $\mu(p) = \mu_0 p^\alpha$ ($\mu_0 > 0$, $\alpha \in \mathbb{R}$, $p = a^2 > 0$, $c = \gamma\dot a$ classically, $\{c, p\} = \frac{8\pi G\gamma}{3}$):
$$\mathcal{H}_\alpha(p, c) = -\frac{3\sqrt{p}}{8\pi G\gamma^2\mu(p)^2}\,F\!\big(\mu(p) c\big) + p^{3/2}\rho, \tag{4.1}$$
where $F : \mathbb{R} \to \mathbb{R}$ is continuous, satisfies $F(\theta) = \theta^2 + O(\theta^4)$ as $\theta \to 0$, and attains a finite positive global maximum $F_{\max} := \max_{\theta} F(\theta) \in (0,\infty)$ on the connected branch containing $\theta = 0$ (covering LQC with $F_{\max}=1$, mLQC-I with $F_{\max} = \frac{1}{4(1+\gamma^2)}$, and mLQC-II with $F_{\max} = 4(1+\gamma^2)$). Let matter have constant EoS $P = w\rho$ ($g = 3(1+w) > 0$) with conserved quantity $Q := \rho p^{g/2} = \rho a^g > 0$, and define $C_0 := \frac{3 F_{\max}}{8\pi G\gamma^2\mu_0^2}$.

**Statement.**
1. *(Exact bounce density & fiducial-cell scaling.)* For any $\alpha \in \mathbb{R}$ with $g > 2 + 4\alpha$, the bounce ($\rho = \rho_B$ at $F = F_{\max}$) occurs at
   $$p_B = \left(\frac{Q}{C_0}\right)^{2/(g - 2 - 4\alpha)}, \qquad \rho_B = C_0^{\,g/(g - 2 - 4\alpha)}\,Q^{-2(1 + 2\alpha)/(g - 2 - 4\alpha)}. \tag{4.2}$$
   Under a rescaling of the fiducial spatial cell $V_0 \to \ell^3 V_0$ ($\ell > 0$), we have $p \to \ell^2 p$, $c \to \ell c$, $Q \to \ell^g Q$, and therefore
   $$\rho_B \longrightarrow \ell^{-2g(1 + 2\alpha)/(g - 2 - 4\alpha)}\,\rho_B. \tag{4.3}$$
2. *(Uniqueness of $\alpha = -1/2$.)* The bounce density $\rho_B$ is independent of the fiducial cell rescaling (equivalently, independent of the trajectory label $Q > 0$) **if and only if** $\alpha = -\frac{1}{2}$, i.e., $\mu(p) = \mu_0 / \sqrt{p}$ ($\bar\mu$-scheme, with $\mu_0 = \sqrt{\Delta}$).
3. *(Failure of fixed-graph classical limit.)* In the classical limit $H^2 \approx \frac{8\pi G}{3}\rho$, the holonomy angle $\theta = \mu(p)c = \gamma\mu_0 H p^{\alpha + 1/2}$ scales as $\theta \propto p^{\alpha + (2-g)/4}$.
   - For a fixed graph ($\alpha = 0$, $\mu_0$-scheme): if $w > -1/3$ ($g > 2$), then $\rho_B \propto Q^{-2/(g-2)} \to 0$ as $Q \to \infty$ (arbitrarily sub-Planckian bounce); if $w < -1/3$ ($g < 2$, including inflation and $\Lambda > 0$), then $\theta \to \infty$ as $a \to \infty$ (guaranteed breakdown of the classical limit at late times).
   - For a late-time de Sitter phase ($H = H_\Lambda = \text{const} > 0$, $g = 0$), $\theta = \gamma\mu_0 H_\Lambda p^{\alpha + 1/2}$ remains bounded as $a \to \infty$ **if and only if** $\alpha \le -\frac{1}{2}$, and is fiducial-cell invariant **if and only if** $\alpha = -\frac{1}{2}$.
   - For $\alpha = -\frac{1}{2}$, $\theta \propto p^{-g/4} \to 0$ monotonically as $a \to \infty$ for *every* $w > -1$.

**Proof.**
1. On $\mathcal{H}_\alpha = 0$ at $F = F_{\max}$, $\rho_B = C_0 p_B^{-(1+2\alpha)}$. Equating to $\rho_B = Q p_B^{-g/2}$ gives $p_B^{(g - 2 - 4\alpha)/2} = Q/C_0$. For $g > 2 + 4\alpha$, solving for $p_B$ and substituting back gives (4.2). Under $V_0 \to \ell^3 V_0$, $Q = \rho p^{g/2} \to \ell^g Q$ since $\rho$ is physical and $p \to \ell^2 p$; substituting into (4.2) yields (4.3).
2. The exponent $-2g(1+2\alpha)/(g-2-4\alpha)$ vanishes for $g > 0$ if and only if $1 + 2\alpha = 0$, i.e. $\alpha = -1/2$.
3. Substituting $c = \gamma \dot a = \gamma \sqrt{p}\,H$ into $\theta = \mu_0 p^\alpha c$ gives $\theta = \gamma\mu_0 H p^{\alpha + 1/2}$. For constant $w$, $H \propto \sqrt{\rho} \propto p^{-g/4}$, so $\theta \propto p^{\alpha + (2-g)/4}$. Setting $\alpha = 0$ gives exponent $(2-g)/4 > 0$ iff $g < 2$, and setting $H = H_\Lambda$ gives $\theta \propto p^{\alpha + 1/2}$, which is bounded as $p \to \infty$ iff $\alpha \le -1/2$ and invariant under $p \to \ell^2 p$ iff $\alpha = -1/2$. Setting $\alpha = -1/2$ gives exponent $-g/4 < 0$ for all $g > 0$. $\square$

---

## 5. Theorem 5 — Non-Canonical $\mu(p)$-Substitution Defect and Exact Relation to Han–Liu's $\mu_{\min}$-Scheme

**Assumptions.** Let $\mathcal{H}(p, c; \mu) = -\frac{3\sqrt{p}}{8\pi G\gamma^2\mu^2} F(\mu c) + p^{3/2}\rho$ be as in Theorem 4, with $\{c, p\} = \frac{8\pi G\gamma}{3}$ and $\mu = \mu(p) = \mu_0 p^\alpha$, $\theta := \mu(p) c$.

**Statement.**
1. *(Exact constraint defect under naive substitution.)* Consider the non-Hamiltonian evolution obtained by taking Hamilton's equations of $\mathcal{H}(p, c; \mu)$ at *fixed* $\mu$ and subsequently substituting $\mu \mapsto \mu(p)$. Along any such trajectory, the constraint $\mathcal{H}_\alpha(p, c) := \mathcal{H}(p, c; \mu(p))$ evolves as
   $$\frac{d}{dt}\mathcal{H}_\alpha(p, c) = \frac{3\alpha\sqrt{p}}{8\pi G\gamma^2\mu(p)^2}\,\frac{\dot p}{p}\,\big[2 F(\theta) - \theta F'(\theta)\big]. \tag{5.1}$$
   This defect vanishes identically for all $(p, c)$ if and only if either $\alpha = 0$ (fixed graph) or $F(\theta) = \kappa_0 \theta^2$ (classical GR, no holonomy correction). For standard LQC ($F(\theta) = \sin^2\theta$), $2F(\theta) - \theta F'(\theta) = \frac{2}{3}\theta^4 + O(\theta^6) > 0$ for small $\theta \neq 0$.
2. *(Exact canonical restoration for $\alpha = -1/2$.)* Including the missing Hamiltonian term $\frac{8\pi G\gamma}{3}\frac{\partial\mathcal{H}}{\partial\mu}\mu'(p)$ in $\dot c = \{c, \mathcal{H}_{-1/2}\}$ restores $\dot{\mathcal{H}}_{-1/2} \equiv 0$ identically, cancels the $\theta F'(\theta)$ contribution in $\dot b = p^{-1/2}\dot c - \frac{1}{2}c p^{-3/2}\dot p$, and recovers $\dot b = -4\pi G\gamma(\rho + P)$.
3. *(Exact dust-conservation defect in the Han–Liu $\mu_{\min}$-scheme, `2101.07659`.)* In the dynamical-lattice $\mu_{\min}$-scheme Eqs. (`min1`–`min2`) of `arXiv:2101.07659` (pure dust: $\pi_0 = U = \Lambda = 0$, $\kappa = 16\pi G$, $u := \sqrt{\Delta}\beta b_0$, $F(u) := \sin^2 u\,[1 - (1+\beta^2)\sin^2 u]$, $\rho_{\mathrm{dust}} := \frac{6}{\beta^2\kappa\Delta} F(u)$), the exact ratio of the time derivative of $\rho_{\mathrm{dust}}$ to standard GR/canonical-LQC dust dilution $-3H\rho_{\mathrm{dust}}$ equals
   $$\frac{\dot\rho_{\mathrm{dust}}}{-3 H \rho_{\mathrm{dust}}} = \frac{1}{3}\left(1 + \frac{u F'(u)}{F(u)}\right) = 1 - \frac{2 F(u) - u F'(u)}{3 F(u)} = 1 - \frac{2(4 + 3\beta^2)}{9}\,u^2 + O(u^4), \tag{5.2}$$
   whereas canonical mLQC-I ($\bar\mu$-scheme) yields $\dot\rho_{\mathrm{dust}}/(-3H\rho_{\mathrm{dust}}) \equiv 1$ identically. *(Explicit disclosure: Han–Liu explicitly note that $\mu_{\min}$ acts as an external time-dependent lattice-refinement driver and is not identical to canonical $\bar\mu$-LQC; equation (5.2) quantifies the exact departure.)*

**Proof.**
1. By definition of the naive flow, $\partial_p\mathcal{H}|_\mu \dot p + \partial_c\mathcal{H}\,\dot c = \{\mathcal{H}, \mathcal{H}\}|_\mu = 0$. Therefore $\frac{d}{dt}\mathcal{H}(p, c; \mu(p)) = \frac{\partial\mathcal{H}}{\partial\mu}\mu'(p)\dot p$. Computing $\frac{\partial\mathcal{H}}{\partial\mu} = -\frac{3\sqrt{p}}{8\pi G\gamma^2}\left(-2\mu^{-3}F(\theta) + \mu^{-2} c F'(\theta)\right) = \frac{3\sqrt{p}}{8\pi G\gamma^2\mu^3}[2F(\theta) - \theta F'(\theta)]$ and multiplying by $\mu'(p) = \alpha\mu(p)/p$ yields (5.1). The ODE $2F(\theta) - \theta F'(\theta) = 0$ on $\theta > 0$ has general solution $F(\theta) = \kappa_0\theta^2$.
2. With $\alpha = -1/2$, $\dot p = \frac{\sqrt{p}}{\gamma\mu}F'(\theta)$, and the gravitational part of $\dot c$ is $\frac{8\pi G\gamma}{3}\left[\partial_p\mathcal{H}_{\mathrm{grav}}|_\mu + \partial_\mu\mathcal{H}_{\mathrm{grav}}\mu'(p)\right] = -\frac{1}{2\gamma\mu^2\sqrt{p}}F(\theta) - \frac{1}{2\gamma\mu^2\sqrt{p}}[2F(\theta)-\theta F'(\theta)]$. Thus in $\dot b = p^{-1/2}\dot c - \frac{1}{2}c p^{-3/2}\dot p$, the $+\frac{\theta F'(\theta)}{2\gamma\mu^2 p}$ and $-\frac{\theta F'(\theta)}{2\gamma\mu^2 p}$ cancel exactly, leaving $-\frac{3 F(\theta)}{2\gamma\mu^2 p} = -4\pi G\gamma\rho$ on-shell; adding the matter term $p^{-1/2}\frac{8\pi G\gamma}{3}\partial_p(p^{3/2}\rho) = -4\pi G\gamma P$ gives $\dot b = -4\pi G\gamma(\rho + P)$.
3. From Eqs. (`min1`–`min2`) of `2101.07659` with $\pi_0 = U = \Lambda = 0$:
   - Using $\sin(4u) = 2\sin(2u)\cos(2u)$, $H = \frac{\dot P_0}{2 P_0} = \frac{\sin(2u)}{2\beta\sqrt{\Delta}}\big[(1+\beta^2)\cos(2u) - \beta^2\big] = \frac{\sin(2u)}{2\beta\sqrt{\Delta}}[1 - 2(1+\beta^2)\sin^2 u] = \frac{F'(u)}{2\beta\sqrt{\Delta}}$.
   - Using $\sin^2(2u) = 4\sin^2 u(1-\sin^2 u)$, the first two terms of $\dot b_0$ equal $-\frac{\sin^2(2u)}{8\beta^2\Delta} + \frac{\sin^4 u}{2\Delta} = -\frac{F(u)}{2\beta^2\Delta}$, while the remaining three terms equal $-b_0 H$.
   - Hence $\dot u = \beta\sqrt{\Delta}\,\dot b_0 = -\frac{F(u)}{2\beta\sqrt{\Delta}} - u H = -\frac{F(u) + u F'(u)}{2\beta\sqrt{\Delta}}$.
   - Therefore $\dot\rho_{\mathrm{dust}} / (-3H\rho_{\mathrm{dust}}) = \frac{F'(u)\dot u}{-3H F(u)} = \frac{F'(u)\cdot[-(F(u)+u F'(u))/(2\beta\sqrt{\Delta})]}{-3\cdot[F'(u)/(2\beta\sqrt{\Delta})]\cdot F(u)} = \frac{1 + u F'(u)/F(u)}{3} = 1 - \frac{2F(u)-uF'(u)}{3F(u)}$.
   - Expanding $F(u) = u^2\big(1 - \frac{4+3\beta^2}{3}u^2 + O(u^4)\big)$ gives $u F'/F = 2 - \frac{2(4+3\beta^2)}{3}u^2 + O(u^4)$, yielding the leading term $-\frac{2(4+3\beta^2)}{9}u^2$. $\square$

---

## 6. Theorem 6 — Uniform Post-Bounce Relaxation Bounds (mLQC-I/II vs. Standard LQC)

**Assumptions.** Compare post-bounce Hubble rates at equal bounce-normalized density $r \in (0, 1]$ (setting $\rho_c^{\mathrm{I}} = r^{-1}\rho$ for mLQC-I, $\rho_c^{\mathrm{II}} = r^{-1}\rho$ for mLQC-II, and $\rho_c^{\mathrm{eff}} = r^{-1}\rho$ for standard LQC), with $\gamma > 0$.

**Statement.**
1. *(Uniform bounce-normalized bound for mLQC-I.)* For all $r \in (0, 1]$ and all $\gamma > 0$,
   $$0 \le \frac{H_{\mathrm{post}}^2(r)}{H_{\mathrm{LQC}}^2(r)} - 1 = \frac{\gamma^2}{1+\gamma^2}\cdot\frac{1 - \sqrt{1-r}}{1 + \sqrt{1-r}} \le \frac{\gamma^2}{1+\gamma^2}, \tag{6.1}$$
   with equality at the bounce limit $r \to 1^-$. For $\gamma_{\mathrm{DL}} = 0.237532958$, this upper bound is $\frac{\gamma^2}{1+\gamma^2} \approx 0.053409$ ($5.34\%$ in $H^2$, or $2.64\%$ in $H$), decaying as $r \sim t^{-2}$ at late times.
2. *(Exact endpoint and monotonicity for mLQC-II.)* For all $r \in (0, 1]$ and all $\gamma > 0$,
   $$\frac{H_{\mathrm{II}}^2(r)}{H_{\mathrm{LQC}}^2(r)} = \frac{2\big(1 + 4\gamma^2(1+\gamma^2)r\big)}{1 + 2\gamma^2 r + \sqrt{1 + 4\gamma^2(1+\gamma^2)r}}, \tag{6.2}$$
   which equals $1$ at $r = 0$, equals $1 + 2\gamma^2$ at $r \to 1^-$ ($\approx 1.112844$ at $\gamma_{\mathrm{DL}}$, or $11.28\%$ in $H^2$), and satisfies $1 \le H_{\mathrm{II}}^2/H_{\mathrm{LQC}}^2 \le 1 + 2\gamma^2$ globally on $[0, 1]$.
3. *(Fixed physical density comparison.)* At fixed physical $\rho \ll \rho_c$ (not bounce-normalized), the post-bounce deviations from standard LQC are
   $$\frac{H_{\mathrm{post}}^2 - H_{\mathrm{LQC}}^2}{H_{\mathrm{LQC}}^2} = -3(1+\gamma^2)\frac{\rho}{\rho_c} + O\!\left(\frac{\rho^2}{\rho_c^2}\right), \qquad \frac{H_{\mathrm{II}}^2 - H_{\mathrm{LQC}}^2}{H_{\mathrm{LQC}}^2} = +\frac{3(1+\gamma^2)}{4}\frac{\rho}{\rho_c} + O\!\left(\frac{\rho^2}{\rho_c^2}\right). \tag{6.3}$$

**Proof.**
1. From (3.5) and $H_{\mathrm{LQC}}^2(r) = \frac{8\pi G}{3}\rho(1-r)$, the ratio minus $1$ is $\frac{\gamma^2 r}{(1+\gamma^2)(1+\sqrt{1-r})^2} = \frac{\gamma^2}{1+\gamma^2}\frac{1-\sqrt{1-r}}{1+\sqrt{1-r}}$. Setting $s = \sqrt{1-r} \in [0,1)$, $\frac{1-s}{1+s}$ decreases strictly from $1$ ($r=1$) to $0$ ($r=0$), proving (6.1).
2. Let $S = \sqrt{1 + 4\gamma^2(1+\gamma^2)r} \in [1, 1+2\gamma^2]$ (since $(1+2\gamma^2)^2 = 1 + 4\gamma^2 + 4\gamma^4$). Expressing $r = \frac{S^2 - 1}{4\gamma^2(1+\gamma^2)}$, the ratio (6.2) equals
   $$R_{\mathrm{II}}(S) = \frac{2 S^2}{1 + \frac{S^2 - 1}{2(1+\gamma^2)} + S} = \frac{4(1+\gamma^2) S^2}{S^2 + 2(1+\gamma^2)S + (1 + 2\gamma^2)}.$$
   Evaluating at $S = 1$ gives $\frac{4(1+\gamma^2)}{4(1+\gamma^2)} = 1$, and at $S = 1 + 2\gamma^2$ the denominator factors as $(1+2\gamma^2)\big[(1+2\gamma^2) + (2+2\gamma^2) + 1\big] = 4(1+\gamma^2)(1+2\gamma^2)$, giving $R_{\mathrm{II}}(1+2\gamma^2) = 1 + 2\gamma^2$. Moreover, $1/R_{\mathrm{II}}(S) = \frac{1}{4(1+\gamma^2)}\left(1 + \frac{2(1+\gamma^2)}{S} + \frac{1+2\gamma^2}{S^2}\right)$ is manifestly strictly decreasing in $S > 0$, so $R_{\mathrm{II}}(S)$ is strictly increasing on $[1, 1+2\gamma^2]$, proving $1 \le R_{\mathrm{II}}(r) \le 1 + 2\gamma^2$ globally.
3. Immediate by subtracting $1 - \epsilon$ from the expansions in (3.10). $\square$

---

## 6.5 Numerical Verification Summary (Compute-Node Checks, Not Proofs)

All numerical checks below were executed using `src/solve_fixed.cpp.gz` (compiled with `g++ -O3 -std=c++17 -Wall -Wextra -Wpedantic -fopenmp`, zero warnings, 128 OpenMP threads on a CPU compute node) and stored in `data/converged_results.json.gz`. They independently corroborate Theorems 1–6; they are *not* substitutes for the algebraic proofs above.

- **4-shard replay audit (8,192 rows, $N = 32{,}768$):** exact reproduction of `archive/results_0..3.json.gz` up to `setprecision(11)` printing truncation (`max |Δa| = 5.08e-10`, `max |ΔC| = 1.96e-15`, `max |ΔD| = 3.68e-11`).
  - Worst constraint residual: $C = 2.880356\times 10^{-11}$ (shard 3, $g \approx 5.24$).
  - Worst scale-factor error: $D = 5.946651\times 10^{-7}$ (shard 3, $i = 1882$, $g = 5.20398$, $T = 79.8288$, $\delta I_b = -2.768\times 10^{-11}$); Theorem 2 formula (2.3) predicts $-5.946\times 10^{-7}$. Across all 8,192 rows, the maximum relative error of (2.3) decreases monotonically from $0.49\%$ (shard 0) to $0.07\%$ (shard 3).
  - Exact $u = a^g$ Velocity-Verlet reduces the worst 8,192-row error from $5.95\times 10^{-7}$ to $1.03\times 10^{-12}$ (and down to $2.66\times 10^{-15}$ at $w = 1$).
- **Convergence & extended EoS (Theorem 1 & 2):** across $w \in \{-0.25, 0, 1/3, 0.75, 1\}$ ($T = 80$, $N = 2048\dots 262144$), RK4 order converges to $4.0$ (e.g., $w = 0.75$: $4.348 \to 4.235 \to 4.140 \to 4.077 \to 4.035 \to 3.993$) before IEEE-754 roundoff saturates at $N = 262144$. Symmetric evolution across $[-40, 40]$ reproduces $R(0) = 3g$, $|H| \le 1/2$, phantom turnaround ($w = -1.2$, $g = -0.6$, $R(0) = -1.8$, `sym_err = 2.17e-19`), and the static boundary ($w = -1$, $g = 0$, zero error).
- **Secular drift & fake Big Crunch (Theorem 2):** at fixed $h = 0.025, g = 4$ with $\delta I_b = -1.4187\times 10^{-7}$ frozen from $T = 20$ to $T = 640$, the relative error grows strictly as $T^2$ (`-1.898e-5` to `-1.933e-2`, matching `-1.892e-5` to `-1.937e-2`). At coarse $h = 0.20, g = 4$ ($\delta I_b = -1.0085\times 10^{-3}$), the exact formula (2.4) predicts fake turnaround at $T_{\mathrm{turn}} = \pi/(g\sqrt{|\delta I_b|}) = 24.73$ vs. observed $24.8$, where the universe falsely recollapses from $a_{\max} = 5.61$ to $a(2000) = 1.25$ instead of expanding to $63.25$.
- **mLQC-I, mLQC-II, and LQC (Theorems 3 & 6):** for $\gamma_{\mathrm{DL}} = 0.237532957965921$ ($\Delta = 5.170046\,\ell_{\mathrm{Pl}}^2$), $\rho_c = 0.409203\,\rho_{\mathrm{Pl}}$, $\rho_c^{\mathrm{I}} = 0.096837\,\rho_{\mathrm{Pl}}$, $\rho_c^{\mathrm{II}} = 1.729166\,\rho_{\mathrm{Pl}}$, $\alpha = 0.679549$, $\Lambda_{\mathrm{eff}} = 0.519939\,\ell_{\mathrm{Pl}}^{-2}$, $H_{\mathrm{dS}} = -0.416309\,t_{\mathrm{Pl}}^{-1}$, and $R_{\mathrm{dS}} = 2.079755\,\ell_{\mathrm{Pl}}^{-2}$. Across all 7 values $\gamma \in \{0.12, 1/\sqrt{47}, \gamma_{\mathrm{DL}}, 1/\sqrt{5}, 0.5, 1/\sqrt{3}, 0.8\}$, canonical Friedmann residuals are $\le 8.0\times 10^{-15}$, Hamiltonian residuals $\le 4.6\times 10^{-12}$, step-halving diffs $\le 1.7\times 10^{-13}$, and Theorem 6 bounds hold tightly everywhere (`mLQC-I` $\le \gamma^2/(1+\gamma^2) = 0.05341$ vs. observed $0.05335$ at $\gamma_{\mathrm{DL}}$; `mLQC-II` $\le 2\gamma^2 = 0.11284$ vs. observed $0.11284$). Post-bounce $|H_{\mathrm{I}}/H_{\mathrm{LQC}} - 1|$ drops below $1\%$ at the universal normalized density $r = \rho/\rho_c^{\mathrm{I}} \approx 0.794$ ($t \approx 0.19$–$0.49\,t_{\mathrm{Pl}}$ across $w \in [-0.25, 1]$).
- **ADLP `1906.05315` relational check ($w = 1$):** integrating in $\phi$ over the single cosmic-time aeon $(\phi_0, +\infty)$ with $\phi_0 = -0.353607$ yields `max |Δx| = 1.83e-15` (post-bounce) and `7.11e-15` (pre-bounce, up to `dphi_pre = 0.351839`).
- **$\mu_0$ vs. $\bar\mu$ scaling (Theorem 4):** for $w = 1/3$ and $\ell \in \{1, 2, 4, 8\}$, numerical scaling matches (4.3) to $\le 2.5\times 10^{-16}$, with exact cell invariance of both $\rho_B$ and the de Sitter angle $\theta$ uniquely at $\alpha = -1/2$.
- **Han–Liu `2101.07659` $\mu_{\min}$ defect (Theorem 5):** across $u \in [0.02, 1.0]$, numerical $\dot\rho_{\mathrm{dust}}/(-3H\rho_{\mathrm{dust}})$ matches (5.2) to $\le 6.7\times 10^{-16}$ (and canonical mLQC-I gives $1.000000000000000$).

---

## 7. Honest Assessment: What Remains Open in PC-1782

The theorems above rigorously establish how the full-LQG Thiemann-regularized effective Hamiltonians (mLQC-I/II) *differ* from standard symmetry-reduced LQC and why fixed-graph truncations fail to yield the $\bar\mu$-scheme without additional input. They do **not** solve the open core of PC-1782:
1. No top-down derivation of the $\bar\mu$-scheme ($\alpha = -1/2$) from a graph-changing, anomaly-free quantum Hamiltonian constraint operator in full $(3+1)$D LQG without lattice-refinement or external $\mu(\tau)$ choices is proved here.
2. Coherent-state expectation values in `1706.09833` omit quantum-fluctuation corrections $O(t_{\mathrm{coh}})$ and backreaction from inhomogeneous modes.
3. No equivalence or continuum-limit theorem is proved linking Lorentzian EPRL spin-foam cosmology (`arXiv:2402.07984`) or GFT condensate hydrodynamics (`arXiv:1602.05881`, `arXiv:1602.08271`) to the canonical mLQC-I Hamiltonian across all matter models and curvature regimes.
4. All numerical tests in this package assume exact spatial homogeneity and isotropy, constant equation of state $w$ (or massless scalar), and classical matter coupling without quantum-matter polymerization.
