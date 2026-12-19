# Module 12 (`G-0`): Single-Substrate Dynamical Law for Gravity and Operational Measurement

**Author:** George Lotishvili (conceptual architecture & operational ontology)
**Mathematical Derivation & Audit:** Theoretical Physics Module `12_substrate_dynamical_law_G0`
**Revision** 2026-12-19, after the source and constraint review

**Status** The TEGR exterior and the exact zero-excitation solution of RefG v6 hold under the assumptions below. Full G-0 remains **OPEN**. See the [audit and reproduction steps](audit.md).

---

## 1. Purpose and Epistemic Discipline

Can a single coframe action generate the exterior clock and ruler relation of the Three-Observer model and also accommodate the RefG v6 fields? H1–H3 define the coframe model and its matter coupling. H4 is an additional selection hypothesis, used in Theorems 2B and 7. The comparisons between detuned theories in Theorems 3 and 4 leave H4 relaxed. Theorems 1–4 concern the coframe, Theorems 5–6 test alternatives, and Theorem 7 checks the vacuum solution of the coupled system.

The tests distinguish a free perturbation from a response to matter. The latter requires an explicit source and a normalization to the measured Newtonian constant. The comparisons with published measurements below are diagnostics. A joint observational fit lies outside this module.

---

## 2. Pre-Metric Substrate Setup (Definitions & Hypotheses)

### 2.1 Operational assumptions and integrability

**Hypothesis H1 (Single Invisible Elastic Substrate):**
There is no pre-existing curved Riemannian spacetime manifold and no directly observable background coordinate grid. The substrate supports both transverse wave propagation (light and gravitational waves) and bulk rarefaction/compression (static gravity).

**Hypothesis H2 (Universal Operational Coframe & Matter Coupling Prescription):**
Ordinary matter, atoms, clocks, rulers, and light rays are collective excitations of the substrate whose local measuring standards define a smooth 4D **elasticity coframe** (tetrad) $e^a{}_\mu(x)$ ($a=0,1,2,3$), with inverse $e_a{}^\mu(x)$ and volume density $e \equiv \det(e^a{}_\mu)$. Bosonic matter and light couple universally to the operational metric
$$g_{\mu\nu}(x) \equiv \eta_{ab}\, e^a{}_\mu(x)\, e^b{}_\nu(x), \qquad \eta_{ab} = \mathrm{diag}(-1,+1,+1,+1),$$
while spin-$1/2$ Dirac fermions couple to $e^a{}_\mu$ using the standard **Levi-Civita spin connection** $\mathring{\omega}^a{}_{b\mu}(e)$ (rather than the flat Weitzenböck connection; cf. Obukhov & Pereira 2003). This coupling prescription is an **explicit physical assumption** required so that fermionic spin does not directly expose the local Lorentz orientation of the coframe.

**Operational definitions.** We use $c=\hbar=1$ except where units are displayed. H2 gives universal free fall for ideal test bodies and a common local clock and ruler standard. The predicted composition dependence and differential clock drift from a separate background grid are zero. A quantitative MICROSCOPE or clock analysis would also require the experimental model.

In a static isotropic chart with $e^0=A(r)\mathrm dt$, $e^i=B(r)\mathrm dx^i$, a stationary observer measures $\mathrm d\tau=A\,\mathrm dt$ and $\mathrm d\ell=B\,|\mathrm d\mathbf x|$. A local proper millimeter spans a coordinate length $(1\,\mathrm{mm})/B$. Restoring $c$, the coordinate light speed is $cA/B$ and the locally measured speed is $c$.

**Theorem 1 (Integrable Dislocation-Free Crystal No-Go — Verified in `verify_G0.py`):**
If the elasticity coframe is purely integrable (gradient of four flat-space displacement coordinates without dislocations, $e^a{}_\mu = \partial_\mu X^a$), then its dislocation/strain tensor vanishes identically,
$$T^a{}_{\mu\nu} \equiv \partial_\mu e^a{}_\nu - \partial_\nu e^a{}_\mu \equiv 0,$$
and the Riemann curvature tensor of the induced operational metric $g_{\mu\nu} = \eta_{ab}\partial_\mu X^a \partial_\nu X^b$ vanishes identically ($R^\rho{}_{\sigma\mu\nu}[g] \equiv 0$).

**Proof.** Where $\det(\partial_\mu X^a)\ne0$ the $X^a$ are local coordinates and the metric in those coordinates is $\eta_{ab}$. Mixed derivatives of smooth $X^a$ commute. The [verification script](verify_G0.py) also calculates the curvature in four dimensions with arbitrary second and third derivatives at a point. This rules out a local tidal field in the integrable class. The result assumes a smooth single-valued coordinate patch.

---

## 3. Most General Quadratic Coframe Elasticity Action

**Hypothesis H3 (Two-Derivative Parity-Even Elastic Energy):**
We vary an invertible coframe with constant coefficients of the three parity-even contractions of first derivatives through torsion. This is the pure-tetrad form of New General Relativity (NGR). The flat teleparallel spin connection is held at zero throughout the orientation tests. The Levi-Civita spin connection in H2 is a different quantity.

Under the local Lorentz group $SO(1,3)$, $T_{\lambda\mu\nu} = e^a{}_\lambda \eta_{ab} T^b{}_{\mu\nu}$ decomposes algebraically into **three irreducible torsion pieces** (note: $t^2, v^2, a^2$ are individually frame-dependent under local Lorentz transformations and are *not* separately measurable at the locally Lorentz-invariant TEGR point):
1. **Vector piece / bulk rarefaction gradient (4 components):** $v_\mu \equiv T^\rho{}_{\rho\mu}$,
2. **Axial piece / rotational twist (4 components)** $a_\mu \equiv \frac{1}{6}\epsilon_{\mu\nu\rho\sigma} T^{\nu\rho\sigma}$, with $\epsilon_{0123}=+1$ in an oriented orthonormal basis and $+e$ in oriented coordinates,
3. **Traceless tensor piece / elastic shear (16 components):** $t_{\lambda\mu\nu} \equiv \frac{1}{2}(T_{\lambda\mu\nu} + T_{\mu\lambda\nu}) + \frac{1}{6}(g_{\nu\lambda}v_\mu + g_{\nu\mu}v_\lambda) - \frac{1}{3}g_{\lambda\mu}v_\nu$.

Let $I_1 \equiv T_{\lambda\mu\nu}T^{\lambda\mu\nu}$, $I_2 \equiv T_{\lambda\mu\nu}T^{\mu\lambda\nu}$, and $I_3 \equiv v_\mu v^\mu$.

**Theorem 2A (Exact Irreducible Identities in Signature $(-,+,+,+)$ — Verified in `verify_G0.py`):**
$$t^2 = \frac{1}{2}I_1 + \frac{1}{2}I_2 - \frac{1}{2}I_3, \qquad v^2 = I_3, \qquad a^2 = -\frac{1}{18}(I_1 - 2I_2).$$
Consequently, the Teleparallel Equivalent of General Relativity (TEGR) scalar $T_{\rm TEGR} \equiv \frac{1}{4}I_1 + \frac{1}{2}I_2 - I_3$ corresponds to the **exact elastic modulus ratio**
$$T_{\rm TEGR} = \frac{2}{3}\,t^2 - \frac{2}{3}\,v^2 + \frac{3}{2}\,a^2 \qquad \Longleftrightarrow \qquad c_t : c_v : c_a = 4 : -4 : 9,$$
in the stated normalization. Both identities are polynomial checks with all 24 torsion components independent subject to antisymmetry.

For a positive tensor kinetic term, absorb the overall normalization into $M_{\rm Pl}^2=(8\pi G_{\rm bare})^{-1}$ and choose $c_t=2/3$. The measured $G_N$ follows from a source in Theorem 3. Define
- $\delta_v \equiv c_v + \frac{2}{3}$ (bulk-to-shear detuning),
- $\delta_a \equiv c_a - \frac{3}{2}$ (twist-to-shear detuning),

with action
$$S_{\rm el}[e] = -\frac{M_{\rm Pl}^2}{2}\int \mathrm d^4 x\, e\left[\frac{2}{3}\,t^2 + \left(-\frac{2}{3} + \delta_v\right)v^2 + \left(\frac{3}{2} + \delta_a\right)a^2\right] + S_{\rm mat}[\psi, e, \mathring{\omega}(e)].$$

**Hypothesis H4 (frame orientation).** With the teleparallel spin connection fixed at zero, we require that changing the local Lorentz orientation of the coframe at fixed metric has no independent dynamics, so all six orientation equations vanish identically for arbitrary fields.

The [measurement axiom, Section 1.3](../../intuitive/RefG_Core_Intuition_GE.md) motivates this choice. H2 specifies what matter measures directly. A field absent from direct matter couplings could still influence the metric through its own dynamics. H4 excludes that possibility for coframe orientation and makes its role in the selection of TEGR explicit.

---

## 4. Stability, Local Lorentz Invariance, and Uniqueness Theorems

Perturb $e^a{}_\mu=\delta^a_\mu+h^a{}_\mu$. With the background identifying the two index spaces, write $h_{\mu\nu}=s_{\mu\nu}+b_{\mu\nu}$. The symmetric part $s_{\mu\nu}=\delta g_{\mu\nu}/2$ has ten components and the antisymmetric part $b_{\mu\nu}$ has six.

### 4.1 Operational Invisibility of Substrate Orientation (LLI Uniqueness)

**Theorem 2B. Consequence of H4 within H3.** Use compactly supported variations of the tetrad while holding the teleparallel spin connection fixed at zero. Independence of its orientation requires all six antisymmetric Euler–Lagrange equations to vanish identically. At quadratic order on Minkowski space this requires
$$\partial\mathcal L^{(2)}_{\rm el}/\partial b_{ab}=0
\quad\text{for arbitrary Fourier amplitudes and momenta}.$$
The coefficients of $b_{03}^2$ and $b_{12}^2$ are $-\delta_v(\omega^2-k^2)/2$ and $-2\delta_a(\omega^2-k^2)/9$ after dividing by $M_{\rm Pl}^2$. Thus $\delta_v=\delta_a=0$ is necessary. At this point $R=-T_{\rm TEGR}+2\mathring{\nabla}_\mu v^\mu$ provides sufficiency at every order. The Einstein–Hilbert action and the TEGR action differ by a surface integral under the stated boundary conditions.

This proves the conditional ratio $4:-4:9$. The [covariant formulation of NGR](https://arxiv.org/pdf/1811.11137#page=2) also admits simultaneous local Lorentz transformations of the tetrad and flat spin connection. That gauge freedom alone imposes no such ratio.

### 4.2 Linear modes and stationary sources

**Theorem 3.** Use $q_\mu=(-\omega,0,0,k)$ with real $k\ne0$ and divide the quadratic action by $M_{\rm Pl}^2$. The 16 components split into independent tensor, pseudoscalar, scalar and two transverse vector blocks. Write $s_{11}=s_{\rm tr}+h_+$, $s_{22}=s_{\rm tr}-h_+$ and $s_{12}=h_\times$. The full block decomposition is checked before gauge fixing.
1. **Tensor sector ($h_+, h_\times$):**
   $$\mathcal{L}_{\rm tens} = (\omega^2 - k^2)(h_+^2 + h_\times^2).$$
   Both polarizations have positive kinetic energy and $c_T=c$ on Minkowski for every detuning in H3.
2. **Axial pseudoscalar sector ($b_{12}$):**
   $$\mathcal{L}_{\rm ax} = -\frac{2}{9}\delta_a(\omega^2 - k^2)\,b_{12}^2.$$
   The pseudoscalar has a positive kinetic term at $\delta_a<0$ and drops out of the quadratic action at $\delta_a=0$.

**Vector constraints.** For one transverse polarization fix $h_{13}=0$ and set $x=h_{01}$, $y=h_{31}$, $z=h_{10}$. A dot denotes a time derivative and a prime a derivative along the wavevector. Up to a divergence,
$$L_{\rm vec}=-\frac{\delta_v}{2}(\dot x-y')^2
 +\frac14(x'-\dot y+z')^2-\frac{\delta_a}{18}(x'-\dot y-z')^2.$$
For $2\delta_a\ne9$ the $z$ equation determines $z'$ on a nonzero spatial mode. Substitution gives
$$L_{\rm red}=-\frac{\delta_v}{2}(\dot x-y')^2+
 \frac{2\delta_a}{2\delta_a-9}(\dot y-x')^2,\qquad
 \det M_{\rm red}=-\frac{4\delta_a\delta_v}{2\delta_a-9}(\omega^2-k^2)^2.$$
The determinant vanishes on the light cone. The sign of the energy follows from the Legendre transform. For $\delta_a\delta_v\ne0$,
$$H_{\rm red}=-\frac{p_x^2}{2\delta_v}+p_x y'
 +\frac{2\delta_a-9}{8\delta_a}p_y^2+p_y x'.$$
Each quadratic block $(p_x,y')$ and $(p_y,x')$ has determinant $-1/4$ and a negative eigenvalue.

**Exceptional case $\delta_a=9/2$.** The unreduced Lagrangian becomes $-\delta_v(\dot x-y')^2/2+z'(x'-\dot y)$. The constraints $p_z=0$ and $p_y=-z'$ eliminate the auxiliary pair for $k\ne0$. Varying $z$ gives $\dot y=x'$. For $\delta_v\ne0$ the constrained Hamiltonian is $-p_x^2/(2\delta_v)+p_x y'+p_y x'$. Both determinants are again $-1/4$. At $\delta_v=0$, varying $x$ also forces $z'=0$ for these modes. The axial sector already has the wrong kinetic sign at $\delta_a=9/2$.

**Surviving linear branches.** When just one square remains in $L_{\rm red}$, variation of the field without a time derivative sets the other field's momentum to zero at $k\ne0$. For $\delta_a=0$, $\delta_v\ne0$, eliminating the scalar auxiliaries gives
$$L_{\rm sc,red}=\frac{3\delta_v-2}{\delta_v}(\omega^2-k^2)s_{\rm tr}^2.$$

| Type | Detunings | Propagating Minkowski modes |
|---|---|---|
| 6, TEGR | $\delta_v=\delta_a=0$ | Two tensors |
| 2 | $\delta_v=0,\ \delta_a<0$ | Two tensors and one axial pseudoscalar |
| 3 | $\delta_a=0,\ \delta_v<0$ or $\delta_a=0,\ \delta_v>2/3$ | Two tensors and one scalar |
| 8 | $\delta_a=0,\ \delta_v=2/3$ | Two tensors, static source obstruction below |

These are free-field results in the conventions of [Bahamonde et al.](https://arxiv.org/abs/2404.02972). The constraint on the Type 3 vector also follows directly from the field equations as in [Golovnev](https://arxiv.org/abs/2605.22329). Nonlinear mode counts, screening and stability of the detuned branches require additional analysis.

**Newtonian normalization.** With $\rho_s=\rho_{\rm phys}/M_{\rm Pl}^2$, a static pressureless source gives
$$L_{\rm stat}=k^2\left[s_{\rm tr}^2-2s_{00}s_{\rm tr}
 -\frac{\delta_v}{2}(s_{00}-2s_{\rm tr})^2\right]+\rho_s s_{00}.$$
At Type 8 the difference of the two field equations requires $\rho_s=0$. This branch fails the linear Newtonian test for ordinary matter. Otherwise
$$s_{00}=\frac{\rho_s(2\delta_v-1)}{k^2(3\delta_v-2)},\qquad
 \frac{G_N}{G_{\rm bare}}=\frac{2(2\delta_v-1)}{3\delta_v-2},\qquad
 \gamma=\frac{s_{\rm tr}}{s_{00}}=\frac{\delta_v-1}{2\delta_v-1}.$$
The last ratio needs $s_{00}\ne0$. At $\delta_v=1/2$ the static lapse response vanishes.

**Stationary frame dragging.** With $\delta g_{\mu\nu}=2s_{\mu\nu}$ and symmetric stress, the off-diagonal source is $J s_{01}$, where $J=-2T_{01}^{\rm phys}/M_{\rm Pl}^2$ in signature $(-,+,+,+)$. The transverse action gives
$$L_{\rm rot}=k^2s_{01}^2-\frac29\delta_a k^2 b_{01}^2+J s_{01},\qquad
 s_{01}=-\frac{J}{2k^2},\qquad \delta_a b_{01}=0.$$
For $\delta_a=0$ the stationary equation leaves $b_{01}$ undetermined. Comparing the same stationary transverse mass current at fixed measured $G_N$ on a branch with a positive finite Newtonian limit gives
$$\frac{g_{0i}^{\rm NGR}}{g_{0i}^{\rm GR}}=
 \frac{G_{\rm bare}}{G_N}=\frac{3\delta_v-2}{2(2\delta_v-1)}=\frac{1+\gamma}{2}.$$
This is unity at $\delta_v=0$ and $5/6$ at $\delta_v=-1$. The normalization agrees with [Ualikhanova & Hohmann, Eqs. 38–44](https://arxiv.org/pdf/1907.08178#page=8) for steady currents. It assumes the validity of the weak-field expansion.

---

## 5. Static spherical branch, horizon and the Three-Observer shell law

For a diagonal static isotropic coframe $e^0 = A(r)\mathrm d t = e^{u(r)}\mathrm d t$, $e^i = B(r)\mathrm d x^i = e^{w_b(r)}\mathrm d x^i$, the axial twist vanishes identically ($a_\mu \equiv 0$), while the exact nonlinear shear and bulk strain invariants are
$$B^2 t^2 = (u' - w_b')^2, \qquad B^2 v^2 = (u' + 2 w_b')^2.$$

**Theorem 4. Static isotropic vacuum solution.** Take $m>0$, $-2<\delta_v\le0$ and $r>m/p_e$ in this chart. The [radial check](verify_radial_boost_and_tdiff.py) varies a separate radial scale before imposing isotropy. The [spherical calculation](test2_exact_healthy_branches_and_spherical.py) tests the candidate roots against the resulting equation. The Hayashi–Shirafuji branch below satisfies $E_u=E_{w_b}=E_{w_r}=0$. For the additional root $p_e=-q_e=4\delta_v/(\delta_v+2)$, the radial residual after dividing out the common factor is
$$E_{w_r}=\frac{16\delta_v mr(3\delta_v-2)}{[4\delta_v r-(\delta_v+2)m]^2}.$$
It is nonzero on $-2<\delta_v<0$. At $\delta_v=0$ the additional root gives $p_e=q_e=0$, outside the parameterization.

1. **Exterior solution.**
   $$A(r) = \left(1 - \frac{m}{p_e r}\right)^{p_e/2}\left(1 + \frac{m}{q_e r}\right)^{-q_e/2}, \qquad B(r) = \left(1 - \frac{m}{p_e r}\right)^{1 - p_e/2}\left(1 + \frac{m}{q_e r}\right)^{1 + q_e/2},$$
   The branch connected to Schwarzschild ($p_e=q_e=2$ at $\delta_v=0$) has
   $$p_e(\delta_v) = \frac{4\delta_v + 2\sqrt{4 - 6\delta_v}}{\delta_v + 2} = 2 - \frac{\delta_v}{2} - \frac{5\delta_v^2}{16} + O(\delta_v^3), \qquad q_e(\delta_v) = \frac{-4\delta_v + 2\sqrt{4 - 6\delta_v}}{\delta_v + 2}.$$
2. **Weak-field expansion.** Identify $m$ by the $1/r$ term of the lapse. Expanding the metric to the required orders gives
   $$\gamma_{\rm PPN} = \frac{\delta_v - 1}{2\delta_v - 1} = 1 - \frac{\delta_v}{2\delta_v - 1}, \qquad \beta_{\rm PPN} = \frac{7\delta_v - 4}{4(2\delta_v - 1)} = 1 - \frac{\delta_v}{4(2\delta_v - 1)}, \qquad 4\beta_{\rm PPN} - \gamma_{\rm PPN} - 3 \equiv 0.$$
   The PPN interpretation assumes a controlled unscreened weak-field expansion. [Ualikhanova & Hohmann](https://arxiv.org/pdf/1907.08178#page=9) also obtain this identity and vanishing preferred-frame parameters in that expansion. Strong coupling of additional modes may limit its applicability.

   **Cassini diagnostic.** [Bertotti, Iess & Tortora, Nature 425, 374–376 (2003)](https://doi.org/10.1038/nature01997) report $\gamma-1=(2.1\pm2.3)\times10^{-5}$. Use the lower edge at two quoted uncertainties, $(2.1-2\times2.3)\times10^{-5}=-2.5\times10^{-5}$. With $d=|\delta_v|$ on the negative branch, $1-\gamma=d/(1+2d)$, so
   $$d\le\frac{2.5\times10^{-5}}{1-2(2.5\times10^{-5})}=\frac1{39998}\simeq2.500125\times10^{-5}.$$
   This is a comparison with the quoted error, conditional on the PPN model. The other Type 3 range $\delta_v>2/3$ gives $1-\gamma>1/2$ by Theorem 3 and fails the same diagnostic. The real $p_e,q_e$ representation above does not extend to that range.

3. **Static singularity and the TEGR limit.** In an orthonormal frame $\mathcal K=4(R_{0101}^2+2R_{0202}^2+2R_{1212}^2+R_{2323}^2)$. For fixed $-2<\delta_v<0$ the leading term as $s_1=1-m/(p_e r)\to0^+$ is
   $$\mathcal{K}(r) \;\sim\; s_1^{2p_e - 8}\,\frac{p_e^4(p_e - 2)^2(7p_e^2 - 4p_e + 12)}{4\,m^4}\,\left(1 + \frac{p_e}{q_e}\right)^{-2(2+q_e)}.$$
   Here $p_e=4(s+1)/(s+4)$ with $s=\sqrt{4-6\delta_v}\in(2,4)$, so $2<p_e<5/2$. Thus $\mathcal K$ diverges and $R=rB$ tends to infinity after a finite minimum. At $s_1=10^{-5}$, the four sample residuals are below $10^{-5}$. The limit in $\delta_v$ is nonuniform. The conclusion applies to this static tetrad and branch. See [Golovnev, Semenova & Vandeev](https://arxiv.org/abs/2305.03420).

   At $\delta_v=0$ the coefficient vanishes and a direct calculation gives $\mathcal K=48m^2/R^6$. The metric horizon at $R=2m$ is regular. The static pure tetrad has divergent $t^2,v^2$ of order $(r-m/2)^{-2}$ and $T_{\rm TEGR}$ of order $(r-m/2)^{-1}$. See also the horizon analysis of [López, Coley & van den Hoogen](https://arxiv.org/abs/2508.20314). In TEGR the freely falling Painlevé–Gullstrand (PG) coframe $e^0=\mathrm dT$, $e^i=\mathrm dx^i+\sqrt{2m/R}\,(x^i/R)\mathrm dT$ with $R=|\mathbf x|$ gives
   $$t^2=v^2=-\frac{9m}{2R^3},\qquad a^2=T_{\rm TEGR}=0.$$
   [Direct evaluation](verify_type8_and_pg_horizon.py) shows that these quantities in the pure-tetrad prescription depend on the choice of coframe. The metric curvature is independent of that choice.
4. **Dynamical Derivation of the Three-Observer Shell Law ($D - \alpha$):**
   Defining areal radius $R(r) = r B(r)$, clock rate $\alpha(r) = A(r)$, and radial ruler factor $D(r) \equiv (\mathrm d R/\mathrm d r)/B(r)$, the operational shell defect obeys
   $$D(r) - \alpha(r) = \frac{\delta_v}{2\delta_v - 1}\,\frac{m}{r} - \frac{\delta_v(4\delta_v - 3)}{2(2\delta_v - 1)^2}\,\frac{m^2}{r^2} + O\!\left(\frac{m^3}{r^3}\right).$$
   At $\delta_v=0$, $D=\alpha$ identically throughout this exterior. The leading term shows necessity for $m>0$ within this family. Axial torsion vanishes in the ansatz, so the shell test admits both TEGR and Type 2. H4, through Theorem 2B, supplies the separate condition $\delta_a=0$.

5. **Geometric critical impact parameter.** The circular null orbit satisfies $\mathrm d(rB/A)/\mathrm dr=0$. Evaluating the minimum of $rB/A$ in [test5](test5_complete_G0_proofs.py) gives $b_{\rm crit}/(3\sqrt3\,m)=0.99999266,\ 0.98662199,\ 0.95775678$ at $\delta_v=-2.5\times10^{-5},-0.05,-0.20$ respectively. A dark shadow would require an inner absorption condition and a model of the emitting material. These are geometric results only.

---

## 6. Two Independent Alternative Substrate Formulations Tested

### 6.1 Quadratic Ruler-Rescaling / Non-Metricity Elasticity (`Newer GR`)

**Theorem 5. Linear symmetry, propagating scalar and matter response.** Work in coincident gauge with $Q_{\alpha\mu\nu}=\partial_\alpha g_{\mu\nu}$, $Q_\alpha=Q_{\alpha\mu}{}^\mu$ and $\tilde Q_\alpha=Q^\mu{}_{\mu\alpha}$. The gravitational density is $M_{\rm Pl}^2\sqrt{-g}\,\mathcal L_Q/2$ with
$$\mathcal L_Q=q_1 Q_{\alpha\mu\nu}Q^{\alpha\mu\nu}+q_2 Q_{\alpha\mu\nu}Q^{\mu\alpha\nu}
 +q_3 Q_\alpha Q^\alpha+q_4\tilde Q_\alpha\tilde Q^\alpha+q_5 Q_\alpha\tilde Q^\alpha.$$
In this section $h_{\mu\nu}=\delta g_{\mu\nu}=2s_{\mu\nu}$ is the full metric perturbation and $H=\eta^{\mu\nu}h_{\mu\nu}$. With canonical tensor normalization $q_1=-1/4$, transverse diffeomorphisms require $q_2+q_4=1/2$. Invariance under the full linearized metric diffeomorphisms fixes $q_3=1/4$ and $q_5=-1/2$, the STEGR quadratic form. The two contractions with coefficients $q_2$ and $q_4$ coincide up to a divergence at quadratic order.

**Vacuum.** For transverse diffeomorphisms $\partial_\mu\xi^\mu=0$ define
$$C=12q_5^2+4q_5+1-8q_3,\qquad U=2q_5+1.$$
Solving the scalar constraints yields $\mathcal L_{Q,\rm sc}^{(2)}=C(\omega^2-k^2)H^2/8$. The propagating trace has positive kinetic energy for $C>0$ and is a ghost for $C<0$. On $C=0$ the free action is the Fierz–Pauli action evaluated on $h'_{\mu\nu}=h_{\mu\nu}-(q_5+1/2)\eta_{\mu\nu}H$. The change of variables is invertible except at $q_5=-1/4$, where it projects out the trace. The entire boundary has two vacuum tensor modes. See [Álvarez et al., Sec. 2](https://arxiv.org/pdf/hep-th/0606019#page=7).

**H2 source test.** In the static scalar gauge $s_{03}=0$ set $x=s_{00}$, $y=s_{33}$, $z=s_{11}=s_{22}$ and $\tau=-x+y+2z$. After dividing by $M_{\rm Pl}^2$ the action for a pressureless source becomes
$$L_{\rm dust}=2k^2\left[-\frac{x^2+y^2+2z^2}{4}+\frac{y^2}{2}
 +q_3\tau^2+q_5\tau y\right]+\rho_s x.$$
For $C=0$ the vector $(-U,-(6q_5+1),U)$ annihilates the gravitational Hessian. Contracting the sourced equations with it gives $U\rho_s=0$. Therefore a nonzero static dust source requires $q_5=-1/2$ and $q_3=1/4$ on that boundary. At the linear Weyl point $(-1/4,3/32)$ in $(q_5,q_3)$ order, the H2 source test **fails**. At STEGR one obtains $x=z=\rho_s/(2k^2)$. A Weyl-compatible trace-projected coupling would change H2, as discussed in [Álvarez et al., Sec. 4](https://arxiv.org/pdf/hep-th/0606019#page=28).

For $C>0$, [solving the sourced system](test3_scalar_coframe_and_nonmetricity.py) gives
$$\frac{\Psi}{\Phi}=\frac{z}{x}=\frac{C-U^2}{C+U^2}.$$
The ratio is unity at $q_5=-1/2$. If the long-range PPN interpretation holds, the same Cassini diagnostic as in Theorem 4 requires $2U^2/(C+U^2)\le 2.5\times10^{-5}$. Further nonlinear and observational tests remain open.

**Nonlinear distinction.** The [nonlinear TDiff deformation of STEGR](https://arxiv.org/pdf/2406.19355#page=3) considered here takes $q_2=1/2$ and $q_4=0$ separately, $q_1=-1/4$, $q_5=-1/2$, $q_3=1/4+\delta q_3$ with $\delta q_3<0$. Results for this slice cannot be extended using only the linear sum $q_2+q_4$. This metric theory and the kinetic scalar-TDiff action of Module 13 are separate constructions.

### 6.2 Alternative scalar coupling to the torsion boundary term

**Theorem 6. Domain of the static reduction and the radial boost constraint.** This subsection tests a standalone scalar–coframe model with no phase source. Denote the boundary term by $\mathcal B=2\mathring{\nabla}_\mu v^\mu=R+T_{\rm TEGR}$, reserving $B$ for the spatial metric factor. Take
$$\mathcal L=-\frac{M_{\rm Pl}^2}{2}T_{\rm TEGR}
 +\frac12 G(\varphi)\mathcal B-\frac12(\partial\varphi)^2-V(\varphi),
 \qquad G(\varphi)=-\xi M_{\rm Pl}\varphi.$$
The [static variation](test4_scalar_boundary_radial.py) uses the Cartesian isotropic coframe of Theorem 4. With $S=u'+2w_b'$, integration by parts gives the radial density per unit solid angle
$$L_r=r^2AB\left[M_{\rm Pl}^2(2u'w_b'+w_b'^2)-\xi M_{\rm Pl}\varphi'S
 -\frac12\varphi'^2-B^2V(\varphi)\right].$$
Varying $\varphi$ before imposing any boundary condition gives
$$Q=r^2AB\left[\varphi'+\xi M_{\rm Pl}S\right],\qquad
 Q'=r^2AB^3 V_{,\varphi}.$$
For $V=0$ the charge is constant. Select $Q=0$, so $\varphi'=-\xi M_{\rm Pl} S$. The radial density reduces to
$$L_r=M_{\rm Pl}^2r^2AB\left[2u'w_b'+w_b'^2+\frac{\xi^2}{2}S^2\right].$$
This equals the isotropic NGR density at $\delta_v=-\xi^2$. Varying $u,w_b$ first and then imposing $Q=0$ gives the same two metric equations. This identity concerns the static radial reduction. A constant nonzero $V$ contributes to the metric equations even when $Q'=0$.

**Massive check.** For $V=m_q^2\varphi^2/2$, $Q'=r^2AB^3m_q^2\varphi$. In the linear static problem around flat space with $\varphi=0$ in the background, [test3](test3_scalar_coframe_and_nonmetricity.py) solves the lapse, spatial metric and scalar equations with a dust source and obtains
$$\frac{\Psi(k)}{\Phi(k)}
 =\frac{(1+\xi^2)k^2+m_q^2}{(1+2\xi^2)k^2+m_q^2}.$$
At fixed $m_q>0$ the ratio tends to unity as $k\to0$. The massless response corresponds to the linear Brans–Dicke parameter $\omega_{\rm BD}=\xi^{-2}$ for $\xi\ne0$. The two-uncertainty Cassini comparison then gives $|\xi|\le1/\sqrt{39998}\simeq0.005000125$ under the same assumptions as Theorem 4. Applying this diagnostic to a finite-range interaction would require the actual spatial response. The phase and modulus in the full v6 theory are treated separately in Theorem 7.

**Time-dependent boost.** In Cartesian coordinates take $e^0=A(t,r)\mathrm dt$, $e^i=B(t,r)\mathrm dx^i$ and vary the boost along $x^i/r$ with infinitesimal rapidity $\lambda(t,r)$. For $S_{\mathcal B}=\int \mathrm d^4x\, e\,G\mathcal B$, the coefficient of $\delta\lambda$ at zero boost per $\mathrm dt\,\mathrm dr\,\mathrm d\vartheta\,\mathrm d\phi$ is
$$2r^2\sin\vartheta\left[\partial_t(B^2)\,\partial_rG
 -\partial_r(B^2)\,\partial_t G\right].$$
The action above contains half this term. In a static metric the constraint reduces to $-2r^2\sin\vartheta\,\partial_r(B^2)\partial_tG=0$ before that factor. Thus an unboosted static coframe with $\partial_r B\ne0$ and $\partial_tG\ne0$ fails this equation. The variation vanishes for Minkowski and homogeneous FLRW data. It also vanishes for $G=F(B)$ even when both vary in space and time. The example $G=B^2$ [checks the cancellation](verify_radial_boost_and_tdiff.py) in units with a constant normalization absorbed into $G$. A full dynamical solution must satisfy the remaining equations and boundary conditions.

A coupling proportional to $F(\varphi)(-T_{\rm TEGR}+\mathcal B)=F(\varphi)R$ would preserve pure-tetrad orientation independence. Its observational limits depend on the choice of $F$, the field background and the potential. The model used below has constant gravitational stiffness.

---

## 7. Conditional TEGR selection and the RefG v6 vacuum

**Theorem 7.** Within H3, imposing H4 selects TEGR by Theorem 2B. Under H2 the surface term relating TEGR to the Einstein–Hilbert action leaves the bulk metric and field equations unchanged for variations with fixed boundary data. This gives the same cosmological equations as the v6 action. Take
$$S_{\rm RefG}[e, \theta, \varphi, \psi] = \int \mathrm d^4 x\, e\left[-\frac{M_{\rm Pl}^2}{2}\left(\frac{2}{3}t^2 - \frac{2}{3}v^2 + \frac{3}{2}a^2\right) + \frac{1}{2}\mathcal{P}_2\big(X - X_0(\varphi)\big)^2 - \frac{1}{2}g^{\mu\nu}\partial_\mu\varphi\,\partial_\nu\varphi - \frac{1}{2}m_q^2\varphi^2\right] + S_{\rm mat}[\psi, e, \mathring{\omega}(e)].$$
Here $X=-g^{\mu\nu}\partial_\mu\theta\partial_\nu\theta/2$, $X_0(\varphi)=X_{00}e^{2\alpha_q\varphi/M_{\rm Pl}}$ and $\mathcal P_2,X_{00},m_q^2>0$. These are the conventions in the project's `v6/manuscript.tex`, lines 99–104.

**Exterior measurement law.** In the Schwarzschild exterior $r>m/2$, $A=(1-m/(2r))/(1+m/(2r))$, $B=(1+m/(2r))^2$, $R=rB$ and $D=\alpha=\sqrt{1-2m/R}$. The field equations determine this result once the coframe action, the coupling and the asymptotically flat branch are chosen.

**Exact coupled equilibrium.** In ingoing PG coordinates the metric is
$$\mathrm ds^2=-\mathrm dT^2+\left(\mathrm dR+\sqrt{2m/R}\,\mathrm dT\right)^2+R^2\mathrm d\Omega^2.$$
Set $\theta=\sqrt{2X_{00}}\,T$ and $\varphi=0$. Since $g^{TT}=-1$ throughout the PG patch with $R>0$, including $R=2m$, one gets $X=X_{00}$ and $\epsilon=X/X_0-1=0$. For $P=\mathcal P_2(X-X_0)^2/2$ this gives $P=P_{,X}=P_{,\varphi}=0$. The modulus gradient, its potential and the derivative of the potential vanish. Hence the phase current, both scalar residuals and the substrate stress vanish. [The full check](verify_G0.py) evaluates the Ricci tensor and the matter terms directly in the regular chart.

**Limit of the perturbation calculation.** At fixed $M^4=2\mathcal P_2X_0^2$, the time kinetic coefficient tends to $2\mathcal P_2X_{00}>0$ on this background. The sound speed satisfies $c_s^2=\epsilon/(2+3\epsilon)$. In the one-sided limit $\epsilon\to0^+$ the cubic operator estimate of `v6/theory.tex`, lines 37–43, behaves as $\Lambda_3/M\sim 2^{-1/8}\epsilon^{7/8}$. The underlying rescaling is singular at zero sound speed. Determining the full unitarity scale requires mixed interactions, physical momenta and radiative effects.

**Connection to finite excitation.** The PG velocity of the freely falling congruence is already nonzero when the phase current and energy flux vanish. This realizes the distinction in [the physical account, §4.1](../../intuitive/RefG_Core_Intuition_GE.md). The exact solution has $x=\varphi/M_{\rm Pl}=0$. The present cosmological scale $M_{\rm sub,0}=M(\varphi_0)$ need not equal $M(0)$. The two boundary values must be checked separately. For constant $x=x_0$ and zero excitation the modulus equation requires $m_q^2 x_0=0$. With $m_q^2>0$ only $x_0=0$ works. A varying modulus can have zero phase current if $X=X_0(x)$, while its own stress still enters the metric equations. [M13-8](../13_tdiff_and_local_cosmic_matching/derivation.md#rolling-modulus) tests these conditions and a local expansion at the cosmological value.

[Module 13, M13-6](../13_tdiff_and_local_cosmic_matching/derivation.md#m13-6) derives the transport equation for small excitation, the static shell identity and a restriction on a smooth static match. The proof of Theorem 7 uses none of those extensions. Nonlinear stability, dynamical matching, the microscopic origin of inertia and nonlinear galactic dynamics remain open.
