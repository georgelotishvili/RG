# Module 13 — Transport and local matching of the RefG substrate

**Author:** George Lotishvili (conceptual architecture & unified substrate ontology)
**Mathematical Derivation & Audit:** Theoretical Physics Module `13_tdiff_and_local_cosmic_matching`
**Revision** 2026-12-19, including the finite energy budget, replenishment and the acoustic outer boundary
**Reproduction** [Audit, checks and scope](audit.md) and [verification script](verify_M13.py)

---

## 1. The physical question

[Module 12, Theorem 7](../12_substrate_dynamical_law_G0/derivation.md) establishes a freely falling equilibrium with $\epsilon=\varphi=0$. Its phase current and stress vanish even at the horizon. What can connect that solution to finite excitation? [M13-6](#m13-6) gives a transport law and a restriction on a static join. M13-3 tests local boundary conditions at two substrate scales. [M13-7](#mass-history) connects shell currents, horizon regularity and the growth budget. [Section 5.6](#radial-evolution) tests time dependence in two linear regimes. [Section 5.7](#finite-stock) bounds the increase in mass from a finite supply and quantifies how much replenishment a doubling would require. [M13-8](#rolling-modulus) tests a slowly evolving local modulus.

We use the single substrate and operational metric of the [physical account, §§1.3, 3.1–3.4, 4.1–4.4](../../intuitive/RefG_Core_Intuition_GE.md). The phase and modulus describe states of that substrate in the v6 action. A current measures transport of phase charge. The energy flux measures energy in excitations. Neither requires a material substance to disappear into the centre. A stationary exterior, a moving Sun and an expanding universe supply different boundary data.

Part I is a comparison with a published theory. Its constant pressure and dust solution enter no RefG equation or numerical input in Part II.

The scalar-TDiff comparison uses Maroto ([2023](https://arxiv.org/abs/2301.05713)), Jaramillo-Garrido et al. ([2023](https://arxiv.org/abs/2307.14861), [2024](https://arxiv.org/abs/2402.17422)), Alonso-López et al. ([2024](https://arxiv.org/abs/2311.16836)), [de Cruz Pérez & Maroto (2025)](https://arxiv.org/abs/2504.02541), [Maroto et al. (2026)](https://arxiv.org/abs/2605.18424) and [de Cruz Pérez et al. (2026)](https://arxiv.org/abs/2607.19494). M13-1 concerns the purely kinetic constant-pressure subclass. The accretion calculation follows [Frolov (2004)](https://arxiv.org/pdf/hep-th/0404216#page=4). [Mukohyama (2005)](https://arxiv.org/abs/hep-th/0502189) motivates a time-dependent dust approximation.

---

## 2. Part I — Scalar TDiff as a literature comparison

Use signature $(-,+,+,+)$, $g=|\det g_{\mu\nu}|$, $s=\sqrt g>0$, $H(s)=f_k(s)/s$ and $X=-g^{\mu\nu}\partial_\mu\psi\,\partial_\nu\psi/2$. We write $f_k$ as a function of $s$ throughout. With a fully diffeomorphism-invariant TEGR gravitational sector, the action is
$$S = \int \mathrm{d}^4x\left[-\frac{M_{\rm Pl}^2}{2}\sqrt{g}\,T_{\rm TEGR}[e] + f_k(s)\,X\right]+S_{\rm mat}[\psi_{\rm mat},e,\mathring{\omega}(e)].$$

### Theorem M13-1 (Exact 4D Bianchi First Integral & Constant-Pressure Coupling — Re-derivation of `arXiv:2504.02541`)
1. Metric variation yields the exact perfect-fluid stress-energy tensor for timelike $\partial_\mu\psi$ ($u_\mu \equiv -\partial_\mu\psi/\sqrt{2X}$):
   $$T_{\mu\nu}^{(\psi)} = (\rho_\psi + P_\psi)u_\mu u_\nu + P_\psi g_{\mu\nu}, \qquad \rho_\psi = (H - s H') X, \qquad P_\psi = (H + s H') X.$$
2. Combining $\nabla_\mu(H(s)\nabla^\mu\psi) = 0$ with $\nabla^\mu T_{\mu\nu}^{(\psi)} = 0$ integrates **exactly in any 4D spacetime** to
   $$s^2\,H'(s)\,X = -\mu_0 = \mathrm{const},$$
   matching the covariant Stückelberg formulation and Eqs. (15–18) of de Cruz Pérez & Maroto (2025) under $Y=1/s$. Thus $\rho_\psi-P_\psi=2\mu_0/s$. Eliminating $X$ to obtain $\rho_\psi+P_\psi=-2\mu_0H/(s^2 H')$ requires $H'\ne0$.
3. On an interval of varying $s$ with $\mu_0>0$, requiring $P=f_k'X=-\rho_\Lambda<0$ gives $(s-\mu_0/\rho_\Lambda) f_k'=f_k$. The derivative of $f_k/(s-\mu_0/\rho_\Lambda)$ vanishes there. With $X>0$ and $f_k>0$, the solution is
   $$f_k(s)=k_0-k_1 s,\qquad k_0,k_1>0,\quad 0<s<k_0/k_1=\mu_0/\rho_\Lambda.$$
   In **any 4D geometry**, this forces $X \equiv X_0 = \mu_0/k_0 = \mathrm{const} > 0$, irrotational geodesic flow ($u^\nu\nabla_\nu u_\mu \equiv 0$), $T_{\mu\nu}^{(\psi)} = \rho_{\rm dust}(x)\,u_\mu u_\nu - \rho_\Lambda g_{\mu\nu}$ with $\rho_\Lambda = k_1 X_0$ and $\rho_{\rm dust}(x) = 2(k_0/s - k_1)X_0 \ge 0$, and dust continuity $\nabla_\mu(\rho_{\rm dust} u^\mu) = 0$.

### Theorem M13-2 (Local solutions, degeneracy and the TDiff sound speed — `verify_M13.py`)
1. **Zero dust.** The boundary $s=k_0/k_1$ admits the Kottler exterior with $\Lambda=k_1 X_0/M_{\rm Pl}^2$. In rescaled Painlevé–Gullstrand Cartesian coordinates take $\mathrm dT_{\rm PG}=(k_0/k_1)\mathrm d\tau$ and $\psi=\sqrt{2X_0}\,T_{\rm PG}$. The pure scalar kinetic prefactor at fixed metric vanishes because $f_k=0$. Mixed perturbations require a separate constraint analysis. In RefG v6 the temporal coefficient tends to $2\mathcal P_2 X_0>0$ as $\epsilon\to0$ while $c_s^2,\Lambda_3\to0$.
2. **Static clock.** In a static zero-shift chart with $g^{tt}=-1/f(r)$ and $\psi=\mu t$, $X=\mu^2/(2f)=X_0$ requires a constant lapse on the fluid support.
3. **Interior dust flow.** In units $G=c=1$, marginally bound geodesics on fixed Schwarzschild have $u^r=-\sqrt{2M/r}$. Conservation gives $\rho_{\rm dust}=\dot M/(4\pi\sqrt{2M}\,r^{3/2})$. It is finite at the future horizon and tends to zero at infinity. To realize the required determinant, keep PG time $T$ with $\psi=\sqrt{2X_0}\,T$ and choose preferred spatial Cartesian coordinates $q^i=q(r)\hat r^i$. For $s(r)=k_0/[k_1+\rho_{\rm dust}(r)/(2X_0)]$ choose $q^3=r^3(k_1+\rho_{\rm dust}/X_0)/k_0$. Then $q^2q'=r^2/s$, so the determinant in the preferred chart is correct and $g^{TT}=-1$ still holds. This choice specifies a TDiff configuration, outside the volume-preserving gauge freedom. The flux $T^r{}_t=\dot M/(4\pi r^2)$ would require metric backreaction for a coupled solution. A nonzero homogeneous outer density requires additional matching.
4. **Quadratic deformation.** Let $f_k(s)=k_0-k_1s+k_2s^2$.
   With $D(s) \equiv k_0^2 - 3k_0 k_2 s^2 + k_1 k_2 s^3$:
   $$c_s^2(s) = -\frac{k_2 s^2\,f_k(s)}{D(s)}, \qquad c_s^2(s) - 1 = -\frac{(k_0 - k_2 s^2)^2}{D(s)}.$$
   For physical backgrounds ($f_k > 0$ and $X = \mu_0/(k_0 - k_2 s^2) > 0$):
   - **Positivity alone ($c_s^2 > 0$)** admits both $k_2 < 0$ ($D > 0$, subluminal) and $k_2 > 0$ when $D < 0$ — which is **strictly superluminal** ($c_s^2 > 1$; explicit example: $k_0 = k_1 = 1, s = \frac{1}{2}, k_2 = 3 \implies f_k = \frac{5}{4}, X = 4\mu_0, D = -\frac{7}{8}, c_s^2 = \frac{15}{14} > 1$).
   - **Gradient stability and subluminal sound** require $D(s)>0$ and $k_2<0$ for $0<c_s^2\le1$ on the stated domain. When $k_2<0$, positivity of $f_k$ further restricts $s<2k_0/(k_1+\sqrt{k_1^2+4|k_2|k_0})$. A nonzero static clock gradient still gives $X\to\infty$ where $f\to0^+$.
5. **Galactic dynamics.** A smooth irrotational dust velocity is single valued. Shell crossing invalidates that description. The equations supply no hydrostatic pressure support or prescription for continuation through a caustic.

---

## 3. Part II — Coupled Local Audit of `RefG v6`

For the phase $\theta$ define $X=-g^{\mu\nu}\partial_\mu\theta\,\partial_\nu\theta/2$. The RefG equations use $c=\hbar=1$ and $M_{\rm Pl}^{-2}=8\pi G$ unless SI units are restored. Write $M_\star$ for a central gravitating mass (star or black hole) and $M_{\rm sub,0}$ for the present substrate energy scale. From the action in `v6/manuscript.tex`, lines 99–104,
$$\mathcal{L}_{\rm sub} = \frac{1}{2}\mathcal{P}_2\left(X - X_0(\varphi)\right)^2 - \frac{1}{2}g^{\mu\nu}\partial_\mu\varphi\,\partial_\nu\varphi - \frac{1}{2}m_q^2\varphi^2, \qquad X_0(\varphi) = X_{00}\,e^{2\alpha_q\varphi/M_{\rm Pl}},$$
with $\epsilon = X/X_0(\varphi) - 1 > 0$, $M^4(\varphi) = 2\mathcal{P}_2 X_0^2$, $\rho_{\rm sub} = M^4\epsilon(1 + \frac{3}{4}\epsilon)$, $P_{\rm sub} = \frac{1}{4}M^4\epsilon^2$, $c_s^2 = \frac{\epsilon}{2+3\epsilon}$.

**Background and scale choices.** In the project's `v6/manuscript.tex` (lines 99–107, 120–124 and 364–375), $x=\varphi/M_{\rm Pl}$ and $M(x)=M_{\rm sub,0}\exp[\alpha_q(x-x_0)]$. Each frozen local benchmark evaluates the coefficients at $x=x_0$. Inserting $x=0$ everywhere would change the coefficients unless $\alpha_q x_0=0$. The energy of the full modulus, including its homogeneous evolution, belongs in the coupled equations. The local test calculations hold the background fixed and omit its metric response.

- The negative-coupling Planck + DESI + Pantheon+ profile crosses $\Delta=2.706$ near **8.5 eV**. The positive branch crosses near 8.3 eV. With abundance constraints the negative branch gives 8.1 eV for PRIMAT and 15.0 eV for PArthENoPE. These descriptive crossings depend on the data and treatment of the abundances. The profile does not select a unique mass.
- **200 eV** illustrates the v6 transfer calculation ($k_{1/2}=19.23\,{\rm Mpc}^{-1}$). Galaxy counts would require a selection function and nonlinear evolution. **1 keV** tests scaling.
- Use $\alpha_q=-0.05$, $h=0.674$ and a fiducial excitation fraction $\Omega_{\rm sub,0}=0.265$, hence $\omega_{\rm sub,0}=h^2\Omega_{\rm sub,0}=0.12038314$. The initial parameter $\omega_{\rm sub,in}$ in the cosmological calculation has a different epoch and normalization. We prescribe a separate local excitation density $\rho_{\rm loc}=0.3\,{\rm GeV}/(c^2\,{\rm cm}^3)=5.348\times10^{-22}\,{\rm kg/m^3}$ to test sensitivity to the environment. Its realization at the Sun or a galactic centre must be derived. No separate population is added.

In SI, $\rho_*=(M_{\rm sub,0}\ {\rm in\ joules})^4/(\hbar^3 c^5)$ and $\rho_{\rm sub,0}=3\Omega_{\rm sub,0}H_0^2/(8\pi G)=2.26\times10^{-27}\,{\rm kg/m^3}$. All densities in the Newtonian formulas below are mass densities. For $z=\rho/\rho_*$ use $\epsilon=2z/(1+\sqrt{1+3z})$ and $c_s=c\sqrt{\epsilon/(2+3\epsilon)}$.

| $M_{\rm sub,0}$ | $\rho_*$ (kg/m³) | $\epsilon_0$ | $c_{s,0}$ (m/s) | $\epsilon_{\rm loc}$ | $c_{s,\rm loc}$ (m/s) |
|---|---:|---:|---:|---:|---:|
| 8.5 eV | $1.2111\times10^{-12}$ | $1.8670\times10^{-15}$ | 9.16 | $4.4158\times10^{-10}$ | 4454.6 |
| 200 eV | $3.712\times10^{-7}$ | $6.0913\times10^{-21}$ | 0.0165 | $1.4407\times10^{-15}$ | 8.05 |

**Check using a joint v6 parameter vector.** The archived `minus_none_2p71` point in `v6/branch_history.json` and the corresponding `inside` row of `module2b_profiles_hessians_diagnostics.msub_brackets` in `v6/analysis/verification_summary.json` give $M_{\rm sub,0}=8.496558$ eV, $\alpha_q=-0.05192158$, $x_{\rm in}=1.798715$, $x_0=2.179880$, $h=0.67865386$ and $B_0=0.25734470$. In the notation of `v6/branch_history.py`,
$$\omega_{\rm sub,0}=h^2B_0=\omega_{\rm sub,in}e^{\alpha_q(x_0-x_{\rm in})}\frac{1+3\epsilon_0/4}{\sqrt{1+\epsilon_0}}.$$
With $\omega_{\rm sub,in}=0.12089459$ this gives $0.11852552$, $\rho_{\rm sub,0}=2.2263\times10^{-27}\,{\rm kg/m^3}$ and $c_{s,0}=9.096$ m/s. The same point has $X_0(x_0)/X_{00}=0.7974265$ and $M(x=0)=9.51476$ eV. These numbers make the difference between the cosmological and vacuum boundary data explicit. The tables use the rounded, common inputs above so that changing the scale isolates its effect.

### M13-3a. Static and accreting solutions on Schwarzschild

Hold the metric and the modulus fixed and neglect the stress of the flow in the gravitational field equations. Set $r_g=GM_\star/c^2$, $y=r/r_g$, $f=1-2/y$, $v=|u^r|$ in units of $c$, and $b=\epsilon_\infty\ge0$ for a reservoir at rest. A stationary radial phase $\theta=\sqrt{2X_\infty}[t+\psi_r(r)]$ gives
$$(1+\epsilon)(f+v^2)=1+b,\qquad y^2\epsilon\sqrt{1+\epsilon}\,v=\Phi,\qquad y^4\epsilon^2(A-f\epsilon)=\Phi^2,\qquad A=b+2/y.$$
Here $\Phi$ is the dimensionless inward shift current. If the modulus varies spatially, $D_X=X_0(r)/X_{0,\infty}$ enters the last equation as $y^4D_X^2\epsilon^2[1+b-fD_X(1+\epsilon)]=\Phi^2$ with the current normalized at infinity. The fixed-background flow tests in M13-3a set $D_X=1$.

**Static fluid.** For $\Phi=0$ on the positive-density branch, $v=0$ and $\epsilon_{\rm stat}=A/f$. At $b=0$ this gives $2/(y-2)$, equal to $1/2$ at $y=6$ and divergent as $y\to2^+$. A regular spherical star with a conserved current and no internal sink has zero stationary net radial flux by regularity at the centre.

**Black hole.** For $y>2$ the maximum of the cubic over positive $\epsilon$ occurs at $2A/(3f)$. Its minimum as a function of $y$ selects the critical inflow,
$$\Phi_{\max}^2(y)=\frac{4y^4 A^3}{27 f^2},\qquad
2b y_c^2+(1-6b)y_c-6=0,\qquad \Phi_c=\Phi_{\max}(y_c).$$
For the resting reservoir problem at $b>0$, the physical stationary branch must satisfy **both** a homogeneous resting exterior at infinity and regular ingoing flow at the future horizon. At $b>0$ and $0<\Phi<\Phi_c$, the larger root tends to $b$ at infinity but diverges at the horizon. The smaller root has $\epsilon_h=\Phi/(4\sqrt{1+b})$ at the horizon and $\epsilon\sim\Phi/(y^2\sqrt b)\to0$ at infinity. Only the critical transonic curve connects the two boundaries. This follows the analysis of [Frolov, Eqs. 17–20](https://arxiv.org/pdf/hep-th/0404216#page=4). With his notation $x=f$, $v_F=v/\sqrt{f+v^2}$, $A_F=1/(1+b)$ and $\alpha_F=\Phi/[4(1+b)^{3/2}]$.

For small $b$, $y_c=6-36b+O(b^2)$ and $\Phi_c=4+18b+O(b^2)$. The finite check $b=0.01$ gives $y_c=5.693321$ and $\Phi_c=4.176475$. Exactly at $b=0$, a useful control is $\Phi=4$, $\epsilon_{\rm acc}=2/y$ and $v=2/\sqrt{y(y+2)}$. Then $\epsilon_{\rm acc}(6)=1/3$ and $\epsilon_{\rm acc}(2)=1$. The static and accreting solutions share the leading weak-field term, with difference $4/[y(y-2)]$.

**The endpoint $b=0$.** Selection by the two asymptotic conditions alone requires $b>0$. At exactly $b=0$ every $0<\Phi<4$ has a regular lower root with $\epsilon_h=\Phi/4$. To see the tail, put $z=f\epsilon/(2/y)$, so $z^2(1-z)=\Phi^2 f^2/(8y)$. On the lower root $z\to0$ at infinity and
$$\epsilon\sim\Phi/(\sqrt{2}\,y^{3/2}),\qquad v\sim\sqrt{2/y}.$$
Both approach zero. Those two asymptotic values alone cannot pick $\Phi=4$. The lower tail agrees with the linear transport law of [M13-6](#m13-6).

For $y>2$, compare $c_s$ with the speed measured by a static observer, $v_{\rm phys}=v/\sqrt{f+v^2}$. At $y=5$ the control has $v_{\rm phys}=0.4000>c_s=0.3536>v=0.3381$. At $y=6$, $v_{\rm phys}=c_s=1/3$. At and inside the horizon the outgoing acoustic tangent has radial component $-v+c_s\sqrt{f+v^2}<0$ for inward flow and $c_s<1$.

**Checks against existing solutions.** In units $c=G=1$ the identity $\rho_{\rm sub}=3P_{\rm sub}+2\sqrt{\rho_*P_{\rm sub}}$ for $\epsilon\ge0$ reproduces the fluid law of [Feng et al., Eqs. 2.5–2.10 and 2.21](https://arxiv.org/pdf/2112.05160#page=4) with $\rho_B=\rho_*/4$. Their conserved density becomes $\rho_*\epsilon\sqrt{1+\epsilon}$. The cold limit gives $r_c=6r_g$ and $64\pi r_g^2\rho_B=16\pi r_g^2\rho_*$. At finite $b$ the energy flux carries the extra factor $\sqrt{1+b}$ relative to this normalized current.

[Brax, Cembranos & Valageas, Eqs. 62, 83–86, 91 and 108](https://arxiv.org/pdf/1909.02614#page=7) study an oscillating real scalar with a quartic interaction. Its weak-field enthalpy agrees for $\rho_a=2\rho_*$. Their isotropic $x_{\rm iso}=r_{\rm iso}/r_s=2.43$ corresponds to $R/r_g=2x_{\rm iso}(1+1/(4x_{\rm iso}))^2\simeq5.91$, close to 6. Their flux scale per solid angle has magnitude $3r_s^2\rho_a/4$ for negligible outer potential, with $r_s=2r_g$. Our cold flux in those units is $2/3$, compared with their 0.66. In their Eddington time $\tilde t=t+r_s\ln(R/r_s-1)$ the cold critical phase is proportional to $\tilde t$, so $-T^{\tilde t}{}_{\tilde t}=\rho_{\rm sub}$, giving $7\rho_a/8$ at the horizon compared with their averaged $\simeq0.9\rho_a$. These are close values for different strong-field equations. [Their Eq. 119](https://arxiv.org/pdf/1909.02614#page=13) estimates core depletion and requires a core density and size. Here $M_\star/\dot M$ measures the instantaneous growth scale of the central object. The fluid critical solution has prior derivations. The tests below concern its applicability with the v6 coefficients and local data.

<a id="finite-branch"></a>

#### M13-3a on a finite interval with negative Bernoulli parameter

The stationary phase frequency $\mu$ defines $b=\mu^2/(2X_0)-1$. At a resting infinity this equals the nonnegative excitation. For a finite domain the same first integrals allow **$-1<b<0$**. Consider the frozen-modulus Schwarzschild test problem only. Since $A=f\epsilon+(1+\epsilon)v^2$, positive excitation outside the horizon requires $2<y<Y=-2/b$. A static profile reaches zero at $Y$. A nonzero current cannot reach that point.

Write $L=\Phi_{\max}^2$. For $2<y<Y$,
$$L=\frac{4y^3(by+2)^3}{27(y-2)^2},\qquad
\text{sign}(L')=\text{sign}\big[2by(y-3)+y-6\big].$$
The bracket is negative through $y=6$. For $2<y<3$ this follows by bounding it from above by its value at $b=-1$. For $y>6$ an extremum requires $b=-(y-6)/[2y(y-3)]$, with minimum
$$b_*=-\frac12+\frac{\sqrt2}{3}\simeq-0.02859548,\qquad y_*=6+3\sqrt2.$$

- For $-1<b\le b_*$ the ceiling decreases from infinity to zero. At $b_*$ it has a stationary inflection. There is no two-sided sonic crossing. A positive quadratic discriminant near $b=-1$ gives roots outside the required domain.
- For $b_*<b<0$ there is an inner minimum $y_1$ and an outer maximum $y_2$,
$$y_1=\frac{12}{1-6b+\sqrt{1+36b(1+b)}},\qquad y_2=-\frac{3}{b\,y_1}.$$
A positive smooth inflow that is regular at the future horizon and subsonic at an exterior point must have $\Phi=\sqrt{L(y_1)}$. It can be subsonic only for $y_1<y<y_t$, where $y_t$ is the unique root of $L(y_t)=L(y_1)$ on $(y_2,Y)$.

**Reason for the restriction.** Set $w=f\epsilon/A-2/3$. The cubic gives
$$w^2(1+w)=\frac4{27}\left(1-\frac{\Phi^2}{L(y)}\right).$$
The regular horizon branch starts with $w<0$. By the [sonic sign identity](#shell-current) a subsonic point has $w>0$. A continuous change requires a zero of the right side with allowed roots on both sides, hence a local minimum of $L$. At $y_1$ the smooth transonic slope is $w'(y_1)=\sqrt{2L''(y_1)/(27L(y_1))}$. Remaining on the same root would give a cusp. At $y_t$ the roots merge with square-root behavior and disappear beyond it. Thus selecting the current does not supply an exterior continuing to the static zero.

For example, $b=-1/40$ gives $y_1=8$, $y_2=15$, $\Phi^2=1536/125$, $w'(y_1)=\sqrt7/108$ and $y_t=20.40551$, while $Y=80$. As a length comparison only, setting $Y r_g=162.2$ pc for the nominal M87* mass gives $b=-3.83553\times10^{-6}$ and $y_t r_g\simeq157.35$ pc. Stellar gravity and the shell's own gravity change that boundary problem. [Test6](test6_finite_branches_and_radial_evolution.py) checks these examples.

### M13-3b. Static Newtonian self-gravity and the Mars constraint

Assume a weak field, $\epsilon\ll1$, spherical hydrostatic equilibrium ($\Phi=0$), a central point source and the quasi-static, long-range response of M13-5. At this order $\rho=\rho_*\epsilon$ and $\epsilon$ is a constant minus twice the dimensionless effective potential. The reference profile without self-gravity is $\rho=A_\rho/r$ with $A_\rho=2r_g\rho_*$. It gives
$$\frac{M_{\rm enc}(R)}{M_\star}=\left(\frac{R}{R_{\rm sg}}\right)^2,\qquad
R_{\rm sg}=\frac{c}{\sqrt{4\pi G\rho_*}}=0.5506\,\mathrm{pc}\quad (200\,\mathrm{eV}).$$
The ratios at $1$ and $3.70\,\mathrm{pc}$ are 3.30 and 45.16. These indicate failure of the test-fluid extrapolation. Including substrate self-gravity in the static Newtonian equations yields
$$ (\nabla^2+k^2)\epsilon=-8\pi r_g\delta^{(3)}(\mathbf r),\qquad
k^2=\frac{8\pi G(1+2\alpha_q^2)\rho_*}{c^2},\qquad
\epsilon(r)=\frac{2r_g}{r}\cos(kr)+C_2\frac{\sin(kr)}{kr}.$$
The exterior solution retains one integration constant $C_2$. At $R_{h,\rm eff}=\pi/k$, $\epsilon=-2r_g/R_{h,\rm eff}<0$ independently of $C_2$. A positive shell of this point-source model must therefore end before $R_{h,\rm eff}\simeq1.22011\,\mathrm{pc}$ at 200 eV. This is a **static** result. The mathematical continuation through negative density is used only to locate a zero.

At $C_2=0$, the cosine changes the reference excitation by a relative $7.79\times10^{-11}$ at Earth and $7.09\times10^{-9}$ at Saturn. Taking $C_2=\epsilon_{\rm loc}$ instead gives relative deviations of $7.29\times10^{-8}$, $1.11\times10^{-7}$ and $6.89\times10^{-7}$ at Earth, Mars and Saturn. At 8.5 eV the same prescription gives 2.24%, 3.41% and 21.3% respectively. A particular choice needs an outer boundary condition.

#### Lower bound for an envelope of specified extent

Assume that the **same static envelope stays nonnegative through radius $R$**, with $0<kR<\pi$. Since $\sin(kR)>0$, $\epsilon(R)\ge0$ implies $C_2\ge-2r_g k\cot(kR)$. Substitution and concavity of sine give
$$\rho(r)\ge\rho_{\min}(r)=\frac{A_\rho}{r}\frac{\sin[k(R-r)]}{\sin(kR)}
\ge A_\rho\left(\frac1r-\frac1R\right),\qquad 0<r\le R.$$
The first inequality is saturated by the solution whose first zero is at $R$. The allowed $C_2$ range depends on $R$. A smaller envelope ending inside the perihelion of Mars has no such lower bound at Mars. Its exterior Newtonian force is inverse square.

**Why the minimum density gives the minimum precession magnitude.** Work to first order in the small spherical perturbation to a Kepler orbit with $0<e<1$, semimajor axis $a$, mean motion $n$ and true anomaly $\nu$. Let $R\ge a(1+e)$, $p=a(1-e^2)$, $r=p/(1+e\cos\nu)$ and $\delta a_r=-GM_{\rm enc}(r)/r^2$. Averaging Gauss' equation over the orbit, then integrating by parts using $M_{\rm enc}'(r)=4\pi r^2\rho(r)$ and $\mathrm dr/\mathrm d\nu=e r^2\sin\nu/p$, gives
$$\langle\dot\varpi\rangle
=\frac{G}{2\pi n a^3 e}\int_0^{2\pi}M_{\rm enc}(r)\cos\nu\,\mathrm d\nu
=-\frac{2G}{n a^4(1-e^2)}\int_0^{2\pi}\rho(r)\,r^4\sin^2\nu\,\mathrm d\nu.$$
The weight for the magnitude is nonnegative throughout the orbit. Hence the density lower bound transfers to $|\langle\dot\varpi\rangle|$ for every admissible $C_2$. The simpler chord bound also gives an analytic check,
$$|\langle\dot\varpi\rangle|\ge
\frac{2\pi G A_\rho}{n a}\sqrt{1-e^2}\left(1-\frac{a}{R}\right).$$
This follows by combining the constant radial acceleration from $A_\rho/r$ with the uniform-density term $-A_\rho/R$. At aphelion the factor in parentheses is $e/(1+e)$.

**Mars comparison.** The inputs are $a=1.52366231\,\mathrm{AU}$, $e=0.09341233$ and $2\pi/n=1.8808476\,\mathrm{yr}$. [Pitjev & Pitjeva, Table 7](https://arxiv.org/pdf/1306.5534#page=15) give a precession uncertainty $\sigma_{\rm tab}=3.7\times10^{-7}$ arcsec/yr. Their density scale $1.4\times10^{-17}\,{\rm kg/m^3}$ comes from the same data. We compare the absolute rate with that uncertainty once, using $Q=|\langle\dot\varpi\rangle|/\sigma_{\rm tab}$.

| Profile or required extent | $Q$ at 8.5 eV | $Q$ at 200 eV | Scale for $Q=1$ |
|---|---:|---:|---:|
| Reference $A_\rho/r$ | 0.00108886 | 333.75 | 46.7925 eV |
| Minimum through $R=9.53707032\,{\rm AU}$ (Saturn semimajor axis) | 0.00091490 | 280.43 | 48.8737 eV |
| Minimum through $R=1.66599116\,{\rm AU}$ (Mars aphelion) | 0.00009302 | 28.51 | 86.5508 eV |

The reference and the chord scale as $M_{\rm sub,0}^4$. For the sine minimum $k\propto M_{\rm sub,0}^2$ also changes. For $0<r<R$ the logarithmic derivative of the shape factor with respect to $k$ times $k$ is $g(k(R-r))-g(kR)>0$, where $g(z)=z\cot z$ decreases on $(0,\pi)$ since $\sin z\cos z<z$. The positive orbital weight gives a unique crossing for each bracketed row. The calculation recomputes $k$ at every trial scale.

Requiring $Q\le1$ makes the last two crossings **conditional upper bounds** for the specified static extents. At 8.5 eV the minimum profiles pass this diagnostic. A larger $C_2$ can increase $Q$. At 200 eV the minimum magnitudes are $1.038\times10^{-4}$ and $1.055\times10^{-5}$ arcsec/yr. A shorter envelope, a wake or a time-dependent profile requires a separate calculation. A confidence limit requires a joint ephemeris fit with covariance. There is no common inferred interval obtained by intersecting these crossings with the cosmological profile.

**Mercury and the shell measurement.** Using module 01's orbit ($a=0.38709893$ AU, $e=0.20563069$, period 87.9691 days), module 12 gives $6\pi r_g/[a(1-e^2)]$ per orbit at first post-Newtonian order, or $42.98$ arcsec/century. The separate first-order Newtonian $A_\rho/r$ correction is $-1.996\times10^{-8}$ at 8.5 eV and $-0.006118$ arcsec/century at 200 eV. This comparison omits mixed corrections and refitting. See [M13-6](#m13-6) for the radial clock and ruler factors.

### M13-3c. Energy flow into an absorbing boundary

At fixed modulus the inward energy rate in mass units is $\dot M=4\pi r_g^2 c\rho_*\sqrt{1+b}\,\Phi_c(b)$. The following numbers use the fiducial cosmic $b=\epsilon_0$. As $b\to0^+$, $t_{\rm inst}=M_\star/\dot M\simeq c^3/(16\pi G^2 M_\star\rho_*)$. This assumes continuous supply and omits metric evolution.

| Central mass | 8.5 eV | 200 eV | 1 keV |
|---|---:|---:|---:|
| Sgr A* ($4.3\times10^6 M_\odot$) | $3.6822\times10^{11}$ yr | $1.2013\times10^6$ yr | $1.9221\times10^3$ yr |
| $10^9 M_\odot$ | $1.5833\times10^9$ yr | $5165.7$ yr | $8.2651$ yr |
| M87* ($6.5\times10^9 M_\odot$) | $2.4359\times10^8$ yr | $794.72$ yr | $1.2716$ yr |
| Mass giving $t_{\rm inst}=13.8$ Gyr | $1.1473\times10^8 M_\odot$ | $374.33 M_\odot$ | $0.59892 M_\odot$ |

**Implication for massive objects.** If we restrict the comparison to $M_{\rm sub,0}\ge8.5$ eV at the same ambient density, the 8.5 eV column gives the longest critical growth time in the interval. Above $1.1473\times10^8 M_\odot$ the instantaneous time is shorter than 13.8 Gyr throughout that range, to the precision shown. For Sgr A*, $10^9 M_\odot$ and M87* it equals 13.8 Gyr at 19.319, 4.947 and 3.098 eV respectively. The latter two crossings lie below this conditional range. A model keeping either large object near its present mass for that long must limit the integrated critical supply. [M13-7](#mass-history) quantifies the restriction and shows why the existence of a massive object by itself does not reject the model. [Frolov, p. 5](https://arxiv.org/pdf/hep-th/0404216#page=5) gives an order-of-magnitude estimate and discusses the difficulty of sustaining the flow.

**Can an imposed supply cross the critical radius?** For Sgr A* prescribe the same $\rho_{\rm loc}$ and use $b=\epsilon_{\rm loc}$ as a trial Bernoulli parameter for the *inner spherical model*. At $v_\infty=100\,{\rm km/s}$, $R_{\rm HL}=2GM_\star/v_\infty^2=3.6989$ pc. Compare the [Hoyle–Lyttleton estimate](https://arxiv.org/pdf/astro-ph/0406166#page=3) $\pi R_{\rm HL}^2\rho_{\rm loc}v_\infty$, four times that rate across a sphere, and the state at 1 pc with $v=\sqrt{2/y}$ and $\epsilon=\epsilon_{\rm loc}$. The moving-source estimate supplies only a trial rate. Its far velocity field differs from a resting spherical reservoir. Set $\eta=\dot M_{\rm trial}/\dot M_{\rm crit}$.

| Sgr A* trial | $M_\star/\dot M_{\rm trial}$ | $\eta$ at 8.5 eV | $\eta$ at 200 eV | $\eta=1$ |
|---|---:|---:|---:|---:|
| Hoyle–Lyttleton | 123.79 Gyr | 2.97445 | $9.7043\times10^{-6}$ | 11.1627 eV |
| Spherical supply at $R_{\rm HL}$ | 30.95 Gyr | 11.89781 | $3.8817\times10^{-5}$ | 15.7865 eV |
| Free fall at 1 pc | 220.2 Gyr | 1.67247 | $5.4565\times10^{-6}$ | 9.6663 eV |

- $\eta>1$ leaves no positive root at $y_c$. Thus none of the three 8.5 eV trials can be passed unchanged through a stationary spherical solution with these parameters.
- $\eta<1$ admits a regular inner root and a separate outer root. At 200 eV the Hoyle–Lyttleton trial gives $\Phi\simeq3.88\times10^{-5}$, $\epsilon_h\simeq9.70\times10^{-6}$ and $\Lambda_3(2r_g)\simeq7.53\times10^{-3}$ eV compared with $\hbar c/(2r_g)=1.55\times10^{-17}$ eV. This tests one local operator.
- $\eta=1$ still requires the correct boundary state. At 9.6663 eV the 1 pc prescription gives $\epsilon=2.6403\times10^{-10}$ on the lower root. The smooth critical exterior at that radius needs $\epsilon\simeq4.1182\times10^{-7}$ on the upper root.

**Which ratios transfer to other masses?** With fixed $\rho_{\rm loc},v_\infty,b$ and scale,
$$\eta_{\rm HL}=\frac{\rho_{\rm loc}}{\rho_*}\frac{(c/v_\infty)^3}{\sqrt{1+b}\,\Phi_c(b)},\qquad
\eta_{\rm sph}=4\eta_{\rm HL}.$$
Both rates in the first ratio scale as $M_\star^2$. At a *fixed physical radius*, the imposed free-fall rate instead scales as $M_\star^{1/2}$, so $\eta_{\rm ff}\propto M_\star^{-3/2}$. At 1 pc the latter ratios are 1.6725, $4.7159\times10^{-4}$ and $2.8457\times10^{-5}$ for Sgr A*, $10^9 M_\odot$ and M87*.

| Trial speed (km/s) | $\eta_{\rm HL}$ at 8.5 eV | $t_{\rm HL}$ for Sgr A* (Gyr) | $t_{\rm HL}$ for $10^9 M_\odot$ (Gyr) | $t_{\rm HL}$ for M87* (Gyr) | $R_{\rm HL}$ for M87* (pc) |
|---:|---:|---:|---:|---:|---:|
| 100 | 2.97445 | 123.79 | 0.5323 | 0.08189 | 5591 |
| 220 | 0.27934 | 1318.15 | 5.668 | 0.8720 | 1155 |
| 350 | 0.06937 | 5307.64 | 22.823 | 3.511 | 456 |

Here $t_{\rm HL}=M_\star/\dot M_{\rm HL}$ is a throughput scale. For M87* at 100 km/s, the assumed supply exceeds the spherical ceiling. Replacing it by that ceiling would give 0.244 Gyr. At 350 km/s feeding all of the assumed supply would give 3.51 Gyr. The first prescription needs a way to handle excess flux and the second needs a compatible outer flow. Taking the smaller rate by hand solves neither boundary problem. All listed speeds and the common local density are illustrative. The radii show why fixing the same environment as the mass changes is a strong assumption.

**Where does neglecting self-gravity fail?** On the resting outer branch the leading enhancement $2r_g/r$ becomes comparable to $b$ at $R_i=2r_g/b$ ([Frolov, Eq. 21](https://arxiv.org/pdf/hep-th/0404216#page=4)). Use the excess $A_\rho/r$ alone to test the extrapolation. For Sgr A* at 100 km/s the estimate $M_{\rm exc}/M_\star=(R/R_{\rm sg})^2$ at $R_{\rm HL}=3.6989$ pc changes from 45.13 at 200 eV to $1.4723\times10^{-4}$ at 8.5 eV. For the latter, $R_{\rm sg}=304.84$ pc, but $R_i\simeq932$ pc with the assumed local density. Extending the estimate that far would give $9.35M_\star$ in excess alone. The fixed Schwarzschild approximation fails before this formal outer scale. This comparison neither locates a physical surface nor applies the static first-zero theorem to an accreting solution.

### M13-3d. Solar supply and light propagation

For a test of the mass budget set $v_\infty=220\,{\rm km/s}$ and $t=4.57$ Gyr. The reference throughput $M_{\rm pass}=\pi(2GM_\odot/v_\infty^2)^2\rho_{\rm loc} v_\infty t=1.6033\times10^{21}$ kg assumes steady exposure. Define $f_{\rm ret}=M_{\min}(R)/M_{\rm pass}$. The minimum profile ending at $R$ has
$$M_{\min}(R)=\frac{4\pi A_\rho}{k^2}\left(\frac{kR}{\sin(kR)}-1\right)\simeq\frac{2\pi A_\rho R^2}{3},\qquad P_{\min}(a)=\frac{c^2\rho_{\min}^2(a)}{4\rho_*}.$$
This integrates the point-source approximation to the origin. For the chord approximation the modeled fraction inside the solar radius is $3u^2-2u^3$ with $u=R_\odot/R$, at most $2.34\times10^{-5}$ for the extents shown. The actual stellar interior is unresolved. In the following table $a$ is the semimajor axis of Mars.

| Trial | 8.5 eV | 200 eV |
|---|---:|---:|
| Mass to aphelion (kg) | $4.6532\times10^{14}$ | $1.4263\times10^{20}$ |
| Required fraction to aphelion | $2.9024\times10^{-7}$ | 0.08896 |
| Required fraction to Saturn semimajor axis | $9.5112\times10^{-6}$ | 2.9153 |
| $P(a)$ for the aphelion cutoff (Pa) | $3.3343\times10^{-14}$ | $1.0220\times10^{-8}$ |
| $R$ if 10% is retained (AU) | 977.91 | 1.76634 |
| $P(a)$ for that 10% case (Pa) | $4.5542\times10^{-12}$ | $2.6432\times10^{-8}$ |
| $P(a)$ for the $A_\rho/r$ reference (Pa) | $4.5684\times10^{-12}$ | $1.4003\times10^{-6}$ |

**Velocity dependence.** At 220 km/s the 200 eV Saturn envelope exceeds the whole trial budget. Keeping the exposure time, density and outer radius fixed gives $M_{\rm pass}\propto v_\infty^{-3}$ and a required fraction proportional to $v_\infty^3$. The speed where that fraction equals one is $220\,{\rm km/s}\,[M_{\rm pass}(220)/M_{\min}]^{1/3}$.

| Trial speed (km/s) | Throughput over 4.57 Gyr (kg) | Required fraction to Saturn at 8.5 eV | Required fraction to Saturn at 200 eV |
|---:|---:|---:|---:|
| 20 | $2.134\times10^{24}$ | $7.15\times10^{-9}$ | 0.00219 |
| 100 | $1.707\times10^{22}$ | $8.93\times10^{-7}$ | 0.2738 |
| 220 | $1.603\times10^{21}$ | $9.51\times10^{-6}$ | 2.915 |
| 350 | $3.982\times10^{20}$ | $3.83\times10^{-5}$ | 11.74 |

At 20 km/s the throughput is 1331 times the 220 km/s value. For 200 eV the budget falls short above 154.0 km/s for Saturn and 492.8 km/s for Mars aphelion. At 8.5 eV all four trial budgets suffice. Its formal thresholds (about 10,384 and 33,228 km/s respectively) put the focusing radius inside the Sun. Already at 617.7 km/s $R_{\rm HL}=R_\odot$. The cold point-source law also becomes unreliable as the speed approaches the sound speed. No all-speed conclusion follows.

At 220 km/s, the reference incident stress $\rho_{\rm loc}v_\infty^2=2.5884\times10^{-11}$ Pa exceeds even the 8.5 eV reference pressure at Mars. Each truncated profile has $P(R)=0$. Comparing a single interior pressure with the incident stress cannot establish retention or stripping. The phase equation supplies no capture fraction. Energy and angular momentum transport, the boundary shape and time evolution have to determine it. The assumed incident motion describes a perturbed environment. No universal friction law for uniform motion is introduced.

**Cassini.** Approximate the [June 2002 conjunction](https://doi.org/10.1038/nature01997) using heliocentric distances of 1.016 AU for Earth and about 7.414 AU for Cassini, a geocentric separation of 8.43 AU and an impact parameter $1.6 R_\odot$. At $220\,{\rm km/s}$ a spherical focusing proxy with the fixed local density gives $|\Delta\gamma_{\rm est}|\simeq1.82\times10^{-21}$. The static $A_\rho/r$ reference gives $1.85\times10^{-19}$ at 8.5 eV and $5.67\times10^{-14}$ at 200 eV. These conditional slope estimates use the transverse potential gradient on a reference ray. A wake, the two-way Doppler signal and a trajectory fit remain **OPEN**.

### M13-4. First zero of a static polytrope

For small $\epsilon$ the equation of state is $P\simeq c^2\rho^2/(4\rho_*)$. In the spherical self-gravitating Newtonian model without a central source, the regular $n=1$ Lane–Emden solution is $\rho(r)=\rho_c\sin(kr)/(kr)$. The first zero for a frozen modulus is $R_h=\sqrt{\pi c^2/(8G\rho_*)}$, as in `v6/manuscript.tex`, line 375. In the quasi-static approximation of M13-5 the first zero becomes $R_{h,\rm eff}=R_h/\sqrt{1+2\alpha_q^2}$.

| Scale | Fixed modulus | Responding modulus, $\alpha_q=-0.05$ |
|---|---:|---:|
| $200\,\mathrm{eV}$ | 1.223 pc | 1.220 pc |
| $8.5\,\mathrm{eV}$ | 0.677 kpc | 0.675 kpc |
| Energy needed for a 10 kpc first zero | 2.212 eV | 2.209 eV |

The 10 kpc values lie below the quoted conditional Planck + DESI + Pantheon+ profile crossings. These radii characterize the stated hydrostatic polytrope. Nonlinear formation of galactic structure and galactic rotation curves remain open.

### M13-5. Modulus source and scope of the local approximation

Varying the action at fixed $X$ gives $P_{,\varphi}=-(\alpha_q/M_{\rm Pl})M^4\epsilon$. With the stated signature,
$$\Box\varphi-m_q^2\varphi=\frac{\alpha_q}{M_{\rm Pl}}(\rho_{\rm sub}-3P_{\rm sub})
=\frac{\alpha_q}{M_{\rm Pl}} M^4\epsilon.$$
Here the trace identity uses energy-density units. The sign agrees with the homogeneous equation in `v6/manuscript.tex`, line 169. For nonrelativistic sources and $r\ll m_q^{-1}$, neglect time derivatives and the modulus mass term. Use the same density perturbation and consistent boundary data in both Poisson equations. The directly sourced part obeys
$$\frac{\delta\varphi}{M_{\rm Pl}}\simeq 2\alpha_q\Phi_{\rm sub},\qquad
\Phi_{\rm eff}=\Phi_{\rm bar}+(1+2\alpha_q^2)\Phi_{\rm sub}.$$
Potentials are in units of $c^2$. The enhancement of the substrate's self-attraction is 0.5% for $\alpha_q=-0.05$. Baryons and light couple to the metric. Choosing $\Phi_{\rm sub}=-(220\,\mathrm{km/s}/c)^2$ for illustration gives $\delta\varphi/M_{\rm Pl}\simeq5.385\times10^{-8}$. A circular speed determines a radial derivative of the total potential. Inferring the substrate potential itself requires a density profile and boundary data.

**Free fall of a substrate perturbation from rest.** For prescribed, static sources, neglect pressure gradients in the perturbation and define $\Delta\Phi_i=\Phi_i(r_{\rm start})-\Phi_i(r_{\rm end})$. If both potential drops are nonnegative and their sum is positive, energy conservation gives
$$f_{\rm sub}=\frac{\Delta\Phi_{\rm sub}}{\Delta\Phi_{\rm bar}+\Delta\Phi_{\rm sub}},\qquad
\frac{\Delta v_{\rm ff}}{v_{\rm ff}}=\sqrt{1+2\alpha_q^2 f_{\rm sub}}-1.$$
The shift reaches $+0.2497\%$ for pure substrate. In a uniform-density illustration around the Sun, the local force ratio at $r=1\,\mathrm{AU}$ is $q=4\pi\rho_{\rm loc}r^3/(3M_\odot)=3.77\times10^{-18}$. Integrating from $2r$ to $r$ gives $\Delta\Phi_{\rm sub}/\Delta\Phi_\odot=3q$, $f_{\rm sub}=3q/(1+3q)$ and a fractional speed change of $2.83\times10^{-18}\%$. This comparison depends on the chosen endpoints.

**Temporal diagnostic.** In the homogeneous low-density limit the fractional background drift over $t_{\rm dyn}$ is approximately $3(1+\alpha_q x')H_0t_{\rm dyn}$, with $x=\varphi/M_{\rm Pl}$ and prime denoting $\mathrm d/\mathrm d\ln a$. Taking $\alpha_q x'\simeq0.0228$ gives $2.12\times10^{-10}$ in one year, $7.65\times10^{-6}$ over $3.70\,\mathrm{pc}/(100\,\mathrm{km/s})$ and $9.40\times10^{-3}$ over $10\,\mathrm{kpc}/(220\,\mathrm{km/s})$. Local velocity divergence, metric sources and time-dependent drag require their own evolution equations. The nonlinear error from freezing the modulus remains open.

<a id="m13-6"></a>

## 4. M13-6. Can the vacuum connect to the finite background?

All results here use H2–H4 of module 12 and the existing phase and modulus action. Set $c=1$ and use $R$ for areal radius. [The geometry and transport script](test4_vacuum_transport_and_geometry.py) computes the curvature identities from the metric and tests the field identities. The sign arguments below specify the boundary hypotheses.

### 4.1. Conservation and the freely falling solution

For a smooth timelike phase define $u_\mu=-\partial_\mu\theta/\sqrt{2X}$, oriented toward the future. The shift equation gives
$$J^\mu=-P_X\nabla^\mu\theta=n u^\mu,\quad
n=\sqrt{2}\mathcal P_2 X_0^{3/2}\epsilon\sqrt{1+\epsilon},\qquad
\nabla_\mu J^\mu=0.$$
Along a regular phase flow line $n(\tau)=n_i\exp[-\int_{\tau_i}^{\tau}\nabla_\mu u^\mu\,{\rm d}\tau']$. For finite integrated expansion, exact zero remains zero. In a homogeneous background $a^3n$ is constant. A finite region can acquire charge through its boundary. A smooth unforced worldline starting at $n=0$ cannot generate positive $n$ locally. This constrains the initial and boundary data of the phase. Excitation energy may exchange with the modulus.

At the module 12 equilibrium the PG congruence is $u^\mu=(1,-\sqrt{2m/R},0,0)$, $m=GM_\star$, even though $J^\mu=0$ and $T^R{}_T=0$. For a first-order spherical perturbation $E=\delta\epsilon$, variations of the metric volume and velocity multiply zero background current. Also $\delta n=\sqrt{2}\mathcal P_2X_{00}^{3/2} E$. Thus
$$\partial_T(R^2E)-\partial_R\big(R^2\sqrt{2m/R}\,E\big)=0,\qquad
R_i^{3/2}=R^{3/2}+\tfrac32\sqrt{2m}\,T,\qquad
E(T,R)=\left(\frac{R_i}{R}\right)^{3/2}E(0,R_i).$$
The Jacobian gives $R^2 E\,{\rm d}R=R_i^2 E(0,R_i)\,{\rm d}R_i$. Infall amplifies an incoming perturbation. A steady linear solution has $E\propto R^{-3/2}$ and tends to zero at infinity. This sector alone cannot match a constant positive asymptotic density. The critical $b\to0^+$ solution of M13-3a has $\epsilon_h=1$ and $\Phi=4$, while the PG equilibrium has both zero. The small-$b$ limit with two stationary boundary conditions is not a perturbation of the PG equilibrium at the horizon. The linear equation controls one combination of perturbations up to breakdown of linearity. Mixed perturbations, caustics and nonlinear stability remain open.

At a putative sharp boundary to vacuum with nonzero normal $s_\mu$, assume no surface source, a continuous metric, a continuously differentiable modulus and continuous normal stress flux from any other sources. Current balance requires $n u^\mu s_\mu=0$ on the excited side. If $n>0$, stress balance then requires $P_{\rm sub}s^\nu=0$, impossible for $\epsilon>0$. A finite step from positive excitation to exact vacuum fails these matching conditions. A continuously vanishing profile requires its own boundary evolution.

### 4.2. Static test of the clock and radial ruler

In a static annulus let $\mathrm ds^2=-\alpha^2\mathrm dt^2+D^{-2}\mathrm dR^2+R^2\mathrm d\Omega^2$ with $\alpha,D>0$. The difference of the radial and time equations gives
$$G^R{}_R-G^t{}_t=\frac{2D^2}{R}\frac{{\rm d}}{{\rm d}R}\ln(\alpha/D)
=8\pi G(\rho+p_r).$$
Here $\rho$ is the total energy density in the static orthonormal frame and $p_r$ its radial stress. This is the static spherical redshift equation, also used by [Visser](https://arxiv.org/abs/hep-th/9203057). The module 12 vacuum has a constant ratio, fixed to one by the time normalization. For a phase at rest, $\rho_{\rm sub}+P_{\rm sub}=M^4\epsilon(1+\epsilon)$, and a static canonical modulus adds $D^2(\varphi')^2$. With nonnegative remaining radial enthalpy, equality $D=\alpha$ throughout an interval is impossible if either contribution is positive there. Thus an exact vacuum measurement law cannot be imposed unchanged inside such a static excitation.

In the weak-field illustrative $A_\rho/R$ profile the leading **phase contribution alone**, restoring SI, is
$$\Delta\ln(\alpha/D)\simeq 4\pi G A_\rho (R_2-R_1)/c^2.$$
From Mercury's semimajor axis to 1 AU this gives $3.06\times10^{-24}$ at 8.5 eV and $9.38\times10^{-19}$ at 200 eV. The clock calibration cancels in the difference. The result is a consistency test of the prescribed profile. It changes no operational definition.

**What happens at a first zero?** Keep $X_0$ fixed and a single stationary phase $\theta=\mu t+\chi(R)$ with zero radial current on the positive branch. Then $\chi'=0$ there. At a first zero $R_b$, $\mu^2=2X_0\alpha(R_b)^2$. A stationary continuation with $\epsilon=0$ would require
$$D^2\chi'^2=2X_0\left[\alpha(R_b)^2/\alpha(R)^2-1\right].$$
Where the lapse increases outwards this is negative. Thus the truncated profiles of M13-3b and M13-3d test the interior up to a prescribed extent. A finite first zero by itself supplies no such stationary vacuum exterior. A varying $X_0$, an evolving boundary or other exterior data require a separate calculation.

### 4.3. A restriction on the static modulus

**Sign test.** Take a smooth static annulus $R_1\le R\le R_2$ with positive $\alpha,D$, no surface source, $\epsilon\ge0$, $m_q^2>0$ and $\alpha_q<0$. A smooth join to the *exact* module 12 vacuum imposes $x(R_1)=x'(R_1)=0$ for $x=\varphi/M_{\rm Pl}$. M13-5 gives, with $p=\alpha D R^2$, $w=\alpha R^2/D$,
$$(p x')'-m_q^2 w x=w\,\alpha_q M^4(x)\epsilon/M_{\rm Pl}^2\le0.$$
Let $U$ solve the homogeneous equation with $U(R_1)=1$, $U'(R_1)=0$. While $U>0$, $(pU')'=m_q^2 wU>0$ implies $U'\ge0$, so $U$ stays positive. Set $W=p(Ux'-xU')$. Then $W(R_1)=0$, $W'=U w\alpha_q M^4\epsilon/M_{\rm Pl}^2\le0$ and $(x/U)'=W/(pU^2)\le0$. Consequently $x(R_2)\le0$. **This static join cannot reach the positive value $x_0=2.179880$ of the sampled negative-coupling history.** The result does not assume a Schwarzschild metric or small excitation. It requires the stated inner data and static equations.

**Independent gradient bound.** Even allowing an arbitrary inner slope, nonnegative radial enthalpy from the other sources implies $(\ln(\alpha/D))'\ge R(x')^2/2$. Cauchy–Schwarz with weights $R$ and $1/R$ gives
$$\ln\!\left[\frac{(\alpha/D)(R_2)}{(\alpha/D)(R_1)}\right]\ge
\frac{[x(R_2)-x(R_1)]^2}{2\ln(R_2/R_1)}.$$
For a hypothetical change from 0 to 2.179880 between 1 AU and 10 kpc the lower bound is 0.11078. Such a change cannot stay uniformly close to the vacuum clock-to-ruler ratio. The radii illustrate the inequality. Neither is an inferred matching radius. The evolving cosmological solution carries time derivatives, and a local field already close to the cosmological value has different inner data. Both lie outside the sign test.

### 4.4. Energy flux and the metric

In regular ingoing coordinates write
$$\mathrm ds^2=-e^{2\psi}F\,\mathrm dv^2+2e^\psi\mathrm dv\,\mathrm dR+R^2\mathrm d\Omega^2,\qquad
F=1-2m(v,R)/R.$$
Here $m$ is the geometrical mass and the $v$ derivative is taken at fixed $R$. Direct curvature evaluation gives the spherical mass balance ([Hayward](https://arxiv.org/abs/gr-qc/9710089))
$$\partial_v m=4\pi G R^2 T^R{}_v,\qquad
T^R{}_v\big|_{F=0}=e^{-\psi}\big[P_X(\partial_v\theta)^2+(\partial_v\varphi)^2\big]$$
for regular fields with only the phase and modulus crossing this surface. A positive flux forces local metric evolution. A strictly stationary spherical metric cannot describe that net flux self-consistently. This derivative at fixed radius is distinct from the derivative along a moving horizon. A test flow can approximate only an interval over which mass changes and the exterior stress are negligible.

### 4.5. Time-dependent response to a finite excitation

There is a controlled dynamical check between the exact PG vacuum and a proposed steady flow. Consider a small spherical excitation $E=\delta\epsilon$ about the module 12 equilibrium, away from the central singularity. Keep only first order in the perturbations, with regular derivatives and no additional matter in the region. The phase pressure and the canonical modulus stress start at second order. Thus the first-order stress is $M(0)^4 E\,u^\mu u_\nu$ with the background PG velocity. This follows from the same action as the vacuum. The velocity field alone transports no energy when $E=0$.

Use the unit-lapse PG ansatz
$$\mathrm ds^2=-\mathrm dT^2+(\mathrm dR+S\,\mathrm dT)^2+R^2\mathrm d\Omega^2,\qquad
\mathfrak m=\tfrac12 R S^2=m+\mu(T,R),\qquad w_0=\sqrt{2m/R}.$$
Direct evaluation for arbitrary $S(T,R)$ gives $G^T{}_T=-2\mathfrak m_{,R}/R^2$, $G^R{}_T=2\mathfrak m_{,T}/R^2$, $G^T{}_R=0$, $G^R{}_R=G^T{}_T+2S_{,T}/R$ and $G^\vartheta{}_\vartheta=G^R{}_R+(R/2)\partial_R G^R{}_R$. At first order $\delta S=\mu/(Rw_0)$, so the temporal and flux equations reduce to
$$\mu_{,R}=4\pi G M(0)^4 R^2 E,\qquad
\mu_{,T}=w_0\,\mu_{,R},\qquad
\mu(T,R)=\mu_i(R_i).$$
The transport law in §4.1 is exactly the compatibility condition for these derivatives. The two pressure equations then vanish at this order. This gives a first-order metric response to arbitrary smooth radial data with $\mu_i'(s)=4\pi G M(0)^4s^2 E(0,s)$. The modulus perturbation $\delta x$ and phase correction $\pi$ defined by $\theta=\sqrt{2X_{00}}(T+\pi)$ obey
$$(\Box_{\rm PG}-m_q^2)\delta x=\alpha_q M(0)^4 E/M_{\rm Pl}^2,\qquad
(\partial_T-w_0\partial_R)\pi=E/2+\alpha_q\delta x.$$
These equations specify the remaining linear field evolution given compatible data. The metric calculation does not require solving them because their independent stress corrections are quadratic about this particular vacuum.

**Finite pulse control.** Write $z=(R_i^{3/2}-(8m)^{3/2})/[(18m)^{3/2}-(8m)^{3/2}]$. Choose $\mu_i=\Delta m\,B(z)$ with $B=0$ for $z\le0$, $B=10z^3-15z^4+6z^5$ for $0<z<1$, and $B=1$ above. Since $B'=30z^2(1-z)^2$ inside, the initial excitation is nonnegative and confined between $8m$ and $18m$. Choose $\Delta m>0$ small enough that $|\mu|/m\ll1$ and $E\ll1$ throughout the exterior. At the fixed background radius $R=2m$, the cumulative increment is zero at $T=28m/3$, half at $T=22m$ and $\Delta m$ at $T=104m/3$. Its flux then vanishes. This control demonstrates a finite response to finite initial charge with no permanent supply. The chosen radii are test data. Extending this result to a moving horizon, a cosmological exterior or higher orders requires solving the corresponding evolution.

### 4.6. What can be transferred to galaxies?

[Frolov, p. 4](https://arxiv.org/pdf/hep-th/0404216#page=4) emphasizes pressure support for a homogeneous configuration lacking angular momentum. The restriction on a smooth single phase can be stated directly. On a smooth timelike patch $\sqrt{2X}\,u=-{\rm d}\theta$ and $u\wedge {\rm d}u=0$. The integral of $\sqrt{2X}\,u$ around a closed loop vanishes for a single-valued phase. This constrains identification with the rotating structures of [§4.2](../../intuitive/RefG_Core_Intuition_GE.md). A conserved phase charge by itself supplies no circulation law. Winding, cores or a collective velocity would need their own derivation within the same substrate. The static polytrope cannot calibrate the vortex scale of module 11.

<a id="mass-history"></a>

## 5. M13-7. Sustained growth and finite supply

### 5.1. What the comparison with 13.8 Gyr establishes

Write $\dot M_\star=\kappa M_\star^2$ for the critical rate of M13-3c, where $\kappa=4\pi G^2\rho_*\sqrt{1+b}\,\Phi_c/c^3$. For fixed ambient density, $b(1+3b/4)=\rho_\infty/\rho_*$. Differentiating the critical envelope at its minimum removes the term proportional to $\mathrm dy_c/\mathrm db$ and gives
$$\frac{\mathrm d\ln\kappa}{\mathrm d\ln\rho_*}
=1-\frac{b(1+3b/4)}{1+3b/2}
\left[\frac{1}{2(1+b)}+\frac{3}{2(b+2/y_c)}\right].$$
At either of the two fiducial densities for $M_{\rm sub,0}\ge8.5$ eV, $b<5\times10^{-10}$ and $y_c\le6$. The subtracted term is at most $5b$, so $\kappa$ increases with scale. This comparison is specific to the critical rate. For example, the prescribed Hoyle–Lyttleton rate at fixed speed and density contains no $\rho_*$. The 8.5 eV cutoff here is a conditional choice of range, not a calibrated universal confidence boundary.

**History test.** Suppose a sequence of instantaneous solutions can be sustained, with dimensionless fraction $\lambda(t)$ of the critical rate, $0\le\lambda\le1$. To isolate its effect, omit all other growth and losses. Then
$$\frac{1}{M_f}=\frac{1}{M_i}-\int_{t_i}^{t_f}\lambda(t)\kappa(t)\,\mathrm dt.$$
This is a conditional evolution model. It does not derive $\lambda(t)$ or justify a stationary metric at nonzero flux. At fixed $\kappa$ and full supply, $M(t_i+\Delta t)=M_i/(1-\Delta t/t_{\rm inst,i})$, with $t_{\rm inst,i}=1/(\kappa M_i)$. Doubling takes $t_{\rm inst,i}/2$. The formal pole indicates failure of indefinite extrapolation. For the present mass used as the initial mass, a sub-13.8 Gyr pole would therefore rule out sustaining that law unchanged over the full future interval. If the rate itself were held constant in mass units the growth would instead be linear.

- **Start at today's mass.** For a maximum future factor $F_M=M_f/M_i>1$, require $\int_{t_i}^{t_f}\lambda(t)\kappa(t)\,\mathrm dt\le(1-1/F_M)/M_i$. Over 13.8 Gyr at the 8.5 eV critical coefficient, requiring at most a doubling limits the time-averaged fraction to **5.74%** for $10^9 M_\odot$ and **0.883%** for M87*. This is a chosen growth criterion. The data used here do not measure either duty fraction.
- **End at today's mass.** With constant coefficients and full supply the inverse is $M_i=M_f/(1+\kappa M_f\Delta t)$. Over the same formal interval it gives $1.0293\times10^8 M_\odot$ for a final $10^9 M_\odot$ and $1.1274\times10^8 M_\odot$ for a final $6.5\times10^9 M_\odot$. These algebraic examples disprove an inference of nonexistence from the instantaneous times. They are not reconstructions of formation times, seeds or past cosmological conditions.

<a id="m87-supply"></a>

#### M87* at 350 km/s. How much of the trial supply can arrive?

Use today's nominal mass $M_i=6.5\times10^9 M_\odot$ as the **start** of a hypothetical $T=13.8$ Gyr interval. Assume cold Hoyle–Lyttleton focusing in a uniform upstream medium as in M13-3c. Let $f(t)$ be the fraction of that instantaneous throughput delivered as net mass growth, including times with no delivery, $0\le f\le1$. This prescription assumes no delay or independent reservoir. Recompute the focusing area as the mass changes. Then
$$\dot M_\star=f(t)\kappa_{\rm HL}(t)M_\star^2,\qquad
\kappa_{\rm HL}=\frac{4\pi G^2\rho_\infty}{v_\infty^3},\qquad
M_f\le 2M_i\quad\Longleftrightarrow\quad
8\pi G^2M_i\int_{t_i}^{t_i+T}\frac{f(t)\rho_\infty(t)}{v_\infty(t)^3}\,\mathrm dt\le1.$$
The integral weights slow intervals more heavily. Replacing $v_\infty(t)$ by its mean generally changes the result.

For constant inputs and full delivery, divide the supply ratio $\eta_{\rm HL}=\kappa_{\rm HL}/\kappa$ by the doubling limit $\lambda_{\max}=1/(2M_i T\kappa)$ using **the same critical coefficient** for both. At 8.5 eV, $\rho_\infty=\rho_{\rm loc}=5.348\times10^{-22}\,{\rm kg/m^3}$ and $v_\infty=350$ km/s,
$$\frac{\eta_{\rm HL}}{\lambda_{\max}}
=2M_iT\kappa_{\rm HL}
\simeq\frac{0.069375}{0.00882572}\simeq 7.86.$$
The full trial exceeds the chosen budget by a factor of **7.86**. It would double the mass in 1.756 Gyr. Varying one input at a time gives the following alternatives (rounded).

| Held fixed | Condition for at most a doubling |
|---|---|
| 350 km/s and full delivery | $\rho_\infty\le 6.804\times10^{-23}\,{\rm kg/m^3}$, about 12.72% of the trial density |
| Trial density and full delivery | $v_\infty\ge695.91$ km/s |
| Trial density and 350 km/s | $\langle f\rangle_T\le0.12722$ for the time average of the delivery fraction |

At fixed $T$ the density ceiling scales as $v_\infty^3/M_i$ and the speed floor as $(M_i\rho_\infty)^{1/3}$. The critical coefficient cancels exactly, including for finite $b$. Changing stiffness alone cannot change this budget **when the delivered rate follows the prescribed law**. Pressure, the available excitation and the ability to carry energy inward may depend on stiffness. A subcritical ratio by itself does not connect a wind to a regular inner flow.

The 350 km/s focusing radius starts at 456 pc, comparable to the stellar scale in §5.2, and grows with $M_\star$. The isolated point-source approximation and replenishment over the full interval are doubtful there. The speed refers to relative motion through the incident excitation. Stellar dispersion cannot supply it directly. The density condition concerns the hypothetical upstream state. **No central density of M87* is measured or selected by this argument.**

### 5.2. An inventory test on M87* scales

Use the nominal $6.5\times10^9M_\odot$ from [EHT VI](https://arxiv.org/abs/1906.11243) and retain a nonrotating geometry as a diagnostic. [Russell et al.](https://arxiv.org/pdf/1504.07633#page=1) quote a 120–220 pc range for the hot gas Bondi radius depending on the mass adopted. [Simon et al.](https://doi.org/10.1093/mnras/stad3309) estimate a stellar mass-equality radius of roughly 5–6 arcsec, possibly larger, using 81.1 pc per arcsec. Their estimate uses a range of fitted black hole masses and stellar mass-to-light ratios (§3.1, Eq. 2). We use their lengths to test the extent of the approximation, retaining the EHT mass in the table. The hot gas and stellar measurements supply no excitation density, relative velocity or matching surface for the phase.

For the cold critical profile $\epsilon=2r_g/R$, the Eddington time of M13-3a gives $-T^{\tilde t}{}_{\tilde t}=\rho_{\rm sub}$ in energy units. The determinant gives the radial weight $4\pi R^2$ in the conserved energy integral. In SI the Killing energy expressed as mass between $2r_g$ and $L$ is
$$\mathcal M_K(L)=4\pi\rho_*r_g(L-2r_g)(L+5r_g),\qquad
\frac{\mathcal M_K}{\dot M_c}=\frac{(L-2r_g)(L+5r_g)}{4r_gc}.$$
The inventory grows as $M_{\rm sub,0}^4$ and this ratio is independent of that scale in the cold limit. On a fixed background with no inward supply across $L$, no other source of energy and a nonnegative remaining inventory, the energy crossing the inner boundary cannot exceed the initial inventory. The ratio measures how long it could pay for the *initial* rate. Cutting off the supply changes the flow. [Section 5.7](#finite-stock) gives the corresponding budget for an evolving spherical geometry and distinguishes the initial throughput from the time needed to deliver a fixed stock at a growing rate.

| $L$ (pc) | $\mathcal M_K/M_\star$ at 8.5 eV | Initial inventory divided by initial rate (Myr) |
|---:|---:|---:|
| 10 | 0.001076 | 0.262 |
| 120 | 0.1550 | 37.75 |
| 220 | 0.5208 | 126.87 |
| 405.5 | 1.769 | 431.0 |
| 486.6 | 2.548 | 620.7 |

The last two rows already need an energy equivalent greater than the central mass. Even at 220 pc the inferred contribution is substantial. The external stellar potential and substrate self-gravity preclude treating that extrapolation as a small perturbation of an isolated Schwarzschild solution. At larger stiffness the inventory problem grows. This calculation tests an assumed profile. It does not establish a reservoir of that size in M87*.

### 5.3. Finite pulse at the same central mass

As an independent control, use the **zero-current vacuum** of §4.5, $M(x=0)=9.51476$ eV from the archived example. Set $L_1=120$ pc, $L_2=220$ pc, $\Delta=L_2^{3/2}-L_1^{3/2}$ and $z=(s^{3/2}-L_1^{3/2})/\Delta$ for initial radius $s$. Prescribe a compact initial *excitation* in mass units,
$$\rho_i(s)=\rho_{\rm loc}(L_1/s)^{3/2}16z^2(1-z)^2\quad (0<z<1),\qquad \rho_i=0\ \text{elsewhere}.$$
The normalization is the existing illustrative local input. The initial perturbation is $E_i=\rho_i/\rho_*(x=0)$. Integrating the shell gives
$$\Delta M=4\pi\rho_{\rm loc}L_1^{3/2}\frac{2\Delta}{3}\frac{16}{30},\qquad
t_{\rm arrival}(s)=\frac{2[s^{3/2}-(2r_g)^{3/2}]}{3c\sqrt{2r_g}}.$$
At fixed $R=2r_g$ the linearized PG flux is $4\pi R^2 c\,\rho_i(R_i)(R_i/R)^{3/2}$. The initial mass integral and the integrated flux both give $9.0434\times10^4 M_\odot$, a fraction $1.3913\times10^{-5}$ of the central mass. In PG time the pulse passes from about 114,596 to 284,466 years after initialization. The peak is $0.9982\,M_\odot/{\rm yr}$, the maximum exterior $E$ is 0.02383, and the flux subsequently vanishes at this order. The amplitudes are diagnostics, not a bound on higher-order errors over the propagation time. This demonstrates one finite history with stipulated inputs. It neither evolves the critical profile into a pulse nor establishes the physical history of M87*.

<a id="m87-shell"></a>

### 5.4. Can stellar motions test an equilibrium envelope?

Start with a local **zero-current** calculation at 8.5 eV and $\alpha_q=-0.05$. For a black hole the [inner boundary](#shell-current) also constrains the allowed current. [Section 5.5](#moving-shell) extends the bound to moving shells. Use the scale quoted in §5.2 to label two true spherical radii $a=81.1$ pc and $2a=162.2$ pc by 1 and 2 arcsec. A sky aperture at either angle includes stars at many true radii.

**Where 7% and 28% come from.** Integrating the reference density $A_\rho/r$ of M13-3b gives $(R/R_{\rm sg})^2$ with $R_{\rm sg}=304.84$ pc. For comparison integrate the self-gravitating point-source family. With $\beta=1+2\alpha_q^2$, $Z=kR$ and $B=C_2/(2r_g k)$ the result is
$$\frac{M_{\rm sub}(<R)}{M_\star}=
\frac{\cos Z+Z\sin Z-1+B(\sin Z-Z\cos Z)}{\beta}.$$

| Static calculation | Inside $a$ | Inside $2a$ |
|---|---:|---:|
| Reference $A_\rho/r$ | 7.078% | 28.311% |
| Including self-gravity, $C_2=0$ | 6.828% | 24.409% |
| Minimum through both radii, first zero at $2a$, $B=-\cot(2ka)$ | 4.961% | 10.104% |

These formal integrals extrapolate the weak-field point-source model to zero radius and omit the stellar potential. The positive static solution diverges at a Schwarzschild horizon. A cutoff also requires an exterior solution (§4.2). The first row also agrees to leading order in $r_g/R$ with the critical energy inventory of §5.2. The two cases describe alternative states of the same excitation.

<a id="shell-current"></a>

#### Which exterior can feed a black hole?

**A stationary spherical solution without sources must carry the same net charge per unit time through every sphere between the shell and the horizon.** With the metric of §4.2 the phase equation gives $\partial_R(\alpha R^2J^R/D)=0$ in a source-free spherical region. In a time-dependent region the difference between the two boundary fluxes changes the charge stored between them (§4.1). This separates three cases.

**Hydrostatic shell.** On a positive branch at rest the current vanishes. This is consistent on a finite exterior interval and is required at a regular stellar centre without a sink. Imposing a nonzero flux at a black hole inside the same steady region would violate conservation. For $\theta=\mu t+\chi(R)$, $\epsilon>0$ and zero current imply $\chi'=0$, hence $X=\mu^2/(2\alpha^2)$. With finite, positive $X_0$ and $\mu\ne0$ this branch becomes singular as the lapse vanishes. The exact zero-excitation free fall of module 12 has different data. At fixed $X_0$ and outward increasing lapse even a continuous inner vacuum boundary cannot start a positive shell outside it, since $1+\epsilon=\alpha(R_b)^2/\alpha(R)^2$ would fall below one.

**Stationary inflow on a fixed geometry.** In M13-3a assume the same frozen modulus, Schwarzschild metric, $b\ge0$, a smooth positive inward solution regular at the future horizon and a subsonic point at $y_o>y_c$. These conditions already select the critical current on a finite interval. Put $\xi=f\epsilon/A$. From the first integrals,
$$v_{\rm phys}^2-c_s^2=\frac{(1+\epsilon)A(2-3\xi)}{(1+b)(2+3\epsilon)}.$$

Regularity gives $\xi\to0$ at the horizon, while subsonic flow requires $\xi>2/3$. At a crossing $\Phi=\Phi_{\max}(y)\ge\Phi_c$. Passage through $y_c$ requires $\Phi\le\Phi_c$, hence $\Phi=\Phi_c$. [Frolov, Eqs. 17–20](https://arxiv.org/pdf/hep-th/0404216#page=4) gives the critical construction for a resting exterior. At $b=0$ the regular subcritical tails in M13-3a lack the required subsonic point. For $b<0$ the [finite-domain analysis](#finite-branch) gives a different domain of existence. A shell mass alone supplies none of these inner boundary data.

**Evolving or self-gravitating environment.** The shell inequality below includes self-gravity and allows ordinary matter. Its solution cannot be identified with a fixed Schwarzschild flow over the entire radial range. Nonzero net flux changes the metric (§4.4). To infer feeding one must match the phase, modulus, geometry and flux through an overlap region or evolve the coupled system, including the available supply. A moving wind in §5.1 imposes different outer data.

There is a quantitative reason for this distinction. For the $b=0$ test solutions $\epsilon_{\rm stat}/\epsilon_{\rm acc}-1=2/(y-2)$, yet the currents are zero and four respectively. At the nominal mass the two radii give

| Radius (pc) | Relative excitation difference | Critical speed in the static frame (km/s) | Critical flow Mach number |
|---|---:|---:|---:|
| 81.1 | $7.6711\times10^{-6}$ | 2.300 | 0.003917 |
| 162.2 | $3.8355\times10^{-6}$ | 1.150 | 0.002770 |

**If the critical connection is realized**, the 8.5 eV cold coefficient of §5.1 gives $t_{\rm double}=1/(2\kappa M_i)=121.795$ Myr for the nominal initial mass. With full critical feeding in active intervals, zero growth between them and fixed $\kappa$, the chosen future doubling budget allows at most 121.795 Myr in total, or 0.8826% of 13.8 Gyr. For partial rates this constrains the integral of $\lambda(t)$ instead. Inferring a shell lifetime would additionally require a law tying the presence of the shell to those active intervals.

#### A lower bound using only the shell

Use hydrostatic equilibrium only on $a\le r\le2a$. Assume the spherical weak-field equations of M13-3b and M13-5, a nonnegative excitation **throughout** that interval, and a nonnegative ordinary mass density $\rho_{\rm bar}(r)$ there. Let $v_c(r)$ denote the circular speed of a metric tracer and $M_1=a v_c^2(a)/G>0$ the corresponding inner dynamical mass. Allow the inner solution to be unknown, but require
$$-\frac{c^2 a^2}{2G}\epsilon'(a)\ge M_1.$$
This is an explicit force condition. It holds for the directly sourced potentials with nonnegative enclosed excitation, since only the substrate feels the extra attraction $(\beta-1)M_{\rm sub}(<a)$ in mass units. An independently imposed modulus gradient could violate it.

Put $s=r/a$, $z=ka$ and $u(s)=r\epsilon(r)/(2GM_1/c^2)$. Primes below denote derivatives with respect to $s$. The hydrostatic relation $\epsilon'=-2\Phi_{\rm eff}'$ and the two Poisson equations give
$$u''+z^2u=-\frac{4\pi a^3}{M_1}s\,\rho_{\rm bar}(as)\le0,\qquad
u(1)-u'(1)\ge1,\qquad u(s)\ge0.$$
Choose $\ell(s)=\cos[z(s-1)]+\sin[z(s-1)]/z$. The Wronskian $W=\ell u'-\ell'u$ starts at $W(1)\le-1$ and obeys $W'=\ell(u''+z^2u)\le0$ while $\ell>0$. At its first zero $\ell$ has negative slope, so $W=-\ell'u\ge0$ there, a contradiction. Thus $\ell$ must be positive through $s=2$, requiring
$$z+\arctan z<\pi.$$
For fixed $\beta=1.005$, $z=0.3771804\,(a/81.1\,{\rm pc})(M_{\rm sub,0}/8.5\,{\rm eV})^2$. Equality occurs at $z=2.02875784$. The resulting condition applies only to the specified static interval,
$$M_{\rm sub,0}<19.7133\,{\rm eV}\sqrt{\frac{81.1\,{\rm pc}}{a}}\quad\text{(coefficient rounded)}.$$

| Static interval $[a,2a]$ (pc) | Threshold (eV) |
|---|---:|
| 10–20 | 56.14 |
| 81.1–162.2 | 19.71 |
| 200–400 | 12.55 |

At 8.5 eV this requires the **inner** radius $a<436.216$ pc (rounded). The inequality gives no existence guarantee or physical outer edge. The [conserved-current proof](#conserved-bound) extends this necessary condition to steady subsonic motion. For a general outer radius $R>a$ the first-zero condition is $k(R-a)+\arctan(ka)<\pi$. As the threshold is approached the minimum below diverges and the weak-field or low-density assumptions can fail. For fixed angles the distance uncertainty also affects $a$. There is no universal upper limit on stiffness from this calculation.

For allowed $z$ write $D=\sin z+z\cos z=z\ell(2)>0$. The homogeneous function $u_{\min}=\sin[z(2-s)]/D$ has unit inner force and vanishes at 2. Its Wronskian with $\ell$ is $-1$. Therefore $[(u-u_{\min})/\ell]'\le0$ and the outer value is nonnegative, so $u\ge u_{\min}$ everywhere. Integrating the density gives
$$\frac{\Delta M_{\rm sub}}{M_1}
=\frac{z^2}{\beta}\int_1^2s\,u(s)\,\mathrm ds
\ \ge\ \frac{2z/D-1}{\beta}=0.04898274\quad\text{at 8.5 eV}.$$
Equality in this local problem requires zero ordinary density in the shell, equality in the inner force condition and zero outer excitation. For illustration, if $M_1=6.5\times10^9M_\odot$, the minimum shell mass is $3.184\times10^8 M_\odot$ and the minimum local density at $a$ is $\rho_*(2GM_1/ac^2)\sin z/D=4.759\times10^{-18}\,{\rm kg/m^3}$. The actual $M_1$ includes all interior sources. The hydrostatic comparison sets the radial current to zero. The [moving supply](#m87-supply) uses an upstream density, while a steady flowing shell must obey §5.5.

#### What a stellar test would have to measure

In the same spherical approximation the interior mass cancels in the difference
$$\frac{2a\,v_c^2(2a)-a\,v_c^2(a)}{G}-\Delta M_{\rm bar}=\Delta M_{\rm sub}.$$
Here $\Delta M_{\rm bar}$ includes the ordinary stellar and gas mass in the shell. The factor $\beta$ acts only in hydrostatic support. At 8.5 eV even dropping the nonnegative ordinary contribution gives the necessary condition $v_c(2a)/v_c(a)\ge0.72422$ (rounded).

[EHT VI](https://arxiv.org/abs/1906.11243) infers a central mass of $6.5\pm0.2$ (statistical) $\pm0.7$ (systematic) in units of $10^9 M_\odot$. [Simon et al., §6.1 and Fig. 13](https://doi.org/10.1093/mnras/stad3309) prefer 8.7 in these units. Their comparison with a different inner light profile gives 5.5 versus 10.2 for otherwise equivalent restricted fits. The [Liepold et al. preprint](https://arxiv.org/abs/2611.05486) reports 5.38 from a triaxial fit to JWST and Keck stellar kinematics. All these values refer to fitted central masses. Subtracting one from another cannot isolate the shell.

The illustrative minimum $0.318\times10^9 M_\odot$ is small compared with the spread of published central fits. That spread is not an error bar on the shell. For a lower fraction $q_{\min}$ the relevant residual is
$$\mathcal R=M_{\rm dyn}(2a)-(1+q_{\min})M_{\rm dyn}(a)-\Delta M_{\rm bar},\qquad M_{\rm dyn}(r)=r v_c^2(r)/G.$$
A necessary condition is $\mathcal R\ge0$. At fixed $q_{\min}$ the variance of $\mathcal R$ is $\mathbf w^{\mathsf T} C\,\mathbf w$ with $\mathbf w=(1,-1-q_{\min},-1)^{\mathsf T}$ and $C$ the joint covariance of the three masses in that order. When $a$ or the speed cap varies, propagate that dependence in the same fit. Present sensitivity to this test has not been demonstrated.

A test needs the same distance and potential for the inner and outer kinematic data. One must solve for the excitation with the stellar and gas sources, vary the luminosity profile, stellar mass-to-light ratio, orbital anisotropy and viewing geometry, and project the motions through each instrument's point-spread function. The measured line-of-sight dispersion cannot replace $v_c$. A joint fit with uncertainties and covariance that puts the residual shell mass below the bound would challenge this static case if its assumptions hold. That observational test remains open.

<a id="moving-shell"></a>

### 5.5. What survives for a slowly moving shell?

A small nonzero velocity is compatible with substantial transport. We can bound the mass in the shell without first fixing the velocity profile. Retain the weak-field, low-density, spherical Poisson equations and directly sourced modulus response of M13-5 on $[a,2a]$. Require a stationary radial phase in this approximation. Neglect time derivatives of the sources, metric and modulus and require that the omitted terms and their radial derivatives stay subleading. The calculation is local. It does not supply a stationary spacetime with nonzero net horizon flux.

**Bernoulli relation.** Let $V$ be the inward speed in a local static frame, $\alpha$ the lapse and $x=\varphi/M_{\rm Pl}$. In units $c=1$ the constant phase frequency satisfies $\mu^2=2X_0(x)(1+\epsilon)\alpha^2/(1-V^2)$. Expand about $\alpha=1+\Phi_{\rm bar}+\Phi_{\rm sub}$ and $x=x_0+\delta x$. To first order in the potentials, $\epsilon$, $\alpha_q\delta x$ and $V^2/c^2$, restoring SI for speeds,
$$\epsilon+V^2/c^2+2\Phi_{\rm eff}=\text{constant},\qquad
\Phi_{\rm eff}=\Phi_{\rm bar}+\Phi_{\rm sub}+\alpha_q\delta x
=\Phi_{\rm bar}+\beta\Phi_{\rm sub}.$$
Let $h_1=2GM_1/(ac^2)$ and use $s,z,u$ from §5.4. Put
$$H=u+s\,V^2/(c^2h_1),\qquad S(s)=4\pi a^3s\rho_{\rm bar}(as)/M_1.$$
Then $H''=-z^2u-S$. The same condition on the inner **effective force** now reads $H(1)-H'(1)\ge1$. It does not constrain the density derivative alone.

**A bound with a specified speed range.** Suppose $V^2\le m^2 c^2\epsilon/2$ throughout the shell, where $m$ caps the Mach number at Newtonian order. Then
$$u\le H\le(1+m^2/2)u,\qquad
\bar z=\frac{z}{\sqrt{1+m^2/2}},\qquad H''+\bar z^2 H\le-S\le0.$$
Apply the same Wronskian argument to $H$ and $\bar z$. It requires $\bar z+\arctan\bar z<\pi$. Since $z^2u\ge\bar z^2H$, the shell mass fraction obeys
$$q=\frac{\Delta M_{\rm sub}}{M_1}\ge
\frac{1}{\beta}\left(\frac{2\bar z}{\sin\bar z+\bar z\cos\bar z}-1\right).$$
For 81.1–162.2 pc and 8.5 eV the hydrostatic floor is 4.8983%. Using only the speed cap at the local sound speed gives a weaker estimate, 3.2246%. Below we also use current conservation. For $m=0.004$ the result rounds to 4.8982%. The last cap is an illustration motivated by the cold test flow. Its validity in M87* would have to be established. A nonzero regular current forces $u(2)>0$, so equality with the zero-edge comparison profile is impossible.

**Direct constraint from the current.** To this order the coefficient relating shift charge to $\epsilon$ is constant. For inward speed $V\ge0$ let $w=V/(c\sqrt{h_1})$. The dimensionless current $j=suw$ is constant by §4.1 and the leading mass rate is $4\pi a^2\rho_* c h_1^{3/2}j$. We have
$$H=u+\frac{j^2}{s u^2},\qquad
\mathcal M^2=\frac{2j^2}{s u^3}\le m^2.$$
For $m>0$ integration of $u\ge[2j^2/(s m^2)]^{1/3}$ gives a second necessary inequality
$$q\ge\frac{z^2}{\beta}\left(\frac{2j^2}{m^2}\right)^{1/3}
\frac35(2^{5/3}-1).$$
<a id="conserved-bound"></a>

#### A stronger comparison using current conservation

The speed-only comparison discards the fact that the same $j$ must pass through the entire shell. Assume all the §5.5 hypotheses, $j>0$ constant, smooth $u>0$ and $\mathcal M\le m\le1$ everywhere. Write
$$d=(jm^2/2)^{2/3},\qquad h=(j/m)^{2/3}(1+m^2/2).$$
The Mach inequality gives $0\le H-u\le d s^{-1/3}\le d$. At fixed $s$ the derivative of $H$ with respect to $u$ is $1-\mathcal M^2\ge0$ on this branch. Evaluating $H$ at the smallest allowed $u$ therefore gives
$$H\ge h(2/s)^{1/3}\ge h,\qquad h/d=2^{2/3}(m^{-2}+1/2)>2.$$

Set $Y=H-d$. Then $u\ge Y\ge h-d>d$, $Y''+z^2Y\le-S\le0$ and $Y(1)-Y'(1)\ge1-d$. With $\ell$ from §5.4 the Wronskian $\ell Y'-\ell'Y$ starts at most at $d-1$ and cannot increase while $\ell>0$. At a first zero of $\ell$ it would equal $\sqrt{1+z^2}\,Y>d$, a contradiction. Hence **$z+\arctan z<\pi$ remains necessary** for a steady subsonic shell with conserved current. The length dependence in §5.4 is unchanged.

Put $\ell_2=\ell(2)$ and use the static minimum $u_{\min}$ of §5.4. The function $(1-d)u_{\min}+(h-d)\ell/\ell_2$ solves the homogeneous equation, has inner force $1-d$ and outer value $h-d$. Subtraction and the same Wronskian comparison give
$$u\ge Y\ge(1-d)u_{\min}+(h-d)\frac{\ell}{\ell_2}.$$
The proof also holds for $d\ge1$. Define the static floor $q_0=(2/\ell_2-1)/\beta$ and $A_\ell=1-2\ell'(2)/\ell_2$. Integration gives
$$q\ge q_{\rm cons}=(1-d)q_0+(h-d)A_\ell/\beta
\ \ge\ (1+h-2d)q_0>q_0.$$
Indeed $\ell_2 A_\ell=z^2\int_1^2 s\ell\,\mathrm ds$ and $\ell_2\beta q_0=z^2\int_1^2 (2-s)\ell\,\mathrm ds$. The first integral is larger. For $j=0$ use the static result directly. Thus **4.8983%** is a common lower bound (rounded) at 8.5 eV and 81.1–162.2 pc even for an unknown steady subsonic current under the stated force and source conditions. The 3.2246% result using the speed cap alone is weaker.

**Sensitivity to the assumed speed.** The next table additionally imposes $M_1=M_\star=6.5\times10^9M_\odot$ and a rate equal to the cold critical normalization, so $j=\sqrt{h_1}$. For each assumed cap use the larger of the direct current bound and the conserved comparison. These are lower bounds on the same mass and need not be attainable.

| Mach cap $m$ | Direct current bound | $q_{\rm cons}$ | Stronger of these two |
|---:|---:|---:|---:|
| 1 | 0.459% | 5.128% | 5.128% |
| 0.1 | 2.130% | 6.444% | 6.444% |
| 0.01 | 9.889% | 12.097% | 12.097% |
| 0.004 | 18.215% | 18.159% | 18.215% |

The direct bound scales as $m^{-2/3}$. The illustrative cap 0.004 was chosen just above the cold test value 0.003917 at $a$. It provides no independent evidence for a large shell. The critical normalization itself also requires a global matching calculation. With only a subsonic cap and this imposed rate the comparison gives **5.128%**. All these statements concern the reduced stationary equations. Time dependence, a sonic transition inside the interval, a source of charge or a different inner force condition require a separate analysis.

#### Local integration check

Set $S=0$ and prescribe $u(1)=1$, $F(1)=1$ for $F=H-sH'$. [Test5](test5_mass_history_and_m87.py) integrates
$$s(1-\mathcal M^2)u'=u(1+\mathcal M^2)-F,\qquad F'=z^2s u.$$
The first equation follows by differentiating $H$ at constant $j$. The integration stays on the subsonic branch and never crosses a sonic point. The shell mass follows independently from $(F(2)-1)/\beta$ and the density integral. In the static control $u=\cos[z(s-1)]$. The same prescribed inner values give $q=0.206506$ at rest and $q=0.206507$ at the imposed cold critical rate. These ratios are close within the reduced equations. Corrections beyond that approximation can exceed their difference.

To control the speed between mesh points, while $u\ge0.9$ use $H''=-z^2u$ and $H\le1+sj^2$ to get
$$u\ge L(s)=1+j^2(s-1/0.9^2)-\tfrac12z^2(1+2j^2)(s-1)^2.$$
For the three trials at zero current, the 350 km/s rate and the critical rate, and a fourth numerical control $j=0.25$, both endpoints have $L>0.9$. Concavity rules out a first crossing of 0.9. The concavity of $\ln(s L^3)$ then bounds $\mathcal M^2$ on the entire interval by $2j^2/\min\{L(1)^3,2L(2)^3\}$. The first three examples satisfy the cap 0.004 and the fourth satisfies 0.5. These initial-value tests impose no inner horizon solution. Any application to M87* must also meet the [current and growth conditions](#shell-current).

<a id="radial-evolution"></a>

### 5.6. Communication, transport and radial evolution

**How fast can the shell respond?** In the §5.5 examples let $t_a=\sqrt{a^3/(GM_1)}$ and $D_0(s)=u(s)/s$. At Newtonian order $c_s=\sqrt{GM_1/a}\sqrt{D_0}$ and $V=\sqrt{GM_1/a}\sqrt2 j/(su)$. An acoustic disturbance moves with the flow plus or minus the sound speed. For strictly subsonic inflow the elapsed times across the entire shell are
$$T_{\rm in,out}=t_a\int_1^2 \frac{\mathrm ds}{\sqrt{D_0}\ \pm\sqrt2 j/(su)},\qquad
T_{\rm adv}=\frac{t_a}{\sqrt2j}\int_1^2 su\,\mathrm ds=\frac{\Delta M_{\rm sub}}{\dot M}\quad(j>0).$$
The plus sign gives inward propagation. The last equality uses constant mass flux at this order. With the nominal inputs $t_a=135,062$ yr. This estimates one interval of length $a$ at the sound speed at its inner edge for $u(1)=1$. The speed decreases outwards.

| Local solution | Inward sound | Outward sound | Transit of the flowing excitation |
|---|---:|---:|---:|
| Static control | 166,805 yr | 166,805 yr | No radial transport |
| Imposed cold critical rate | 166,251 yr | 167,362 yr | 50.30 Myr |

The 114,596 yr in §5.3 refers to advection from 120 pc to the background horizon on the zero-current PG solution. The 121.795 Myr doubling time assumes continuing critical growth. For the 50.30 Myr transit time, the [finite-stock calculation](#finite-stock) gives a critical exposure of 41.69 Myr if the rate grows with the central mass. Neither propagation nor transit times measure the time to select the critical current. A profile can communicate pressure changes much faster than its excitation crosses the shell.

#### Time-dependent control with no flux through the edges

Use the same leading equations with fixed ordinary sources, the directly sourced quasi-static response of the modulus, and no ordinary matter in the shell. Adopt dimensionless time $\tau=t/t_a$, density variable $D=\epsilon/h_1$ and **outward** speed $W$ in units of $\sqrt{GM_1/a}$. Here $D$ is local to this calculation. With $F$ the effective mass in units of $M_1$,
$$D_\tau=-\frac{1}{s^2}(s^2DW)',\qquad
W_\tau+WW'=-D'-F/s^2,\qquad F'=z^2s^2D.$$
Take the static control $D_0=\cos[z(s-1)]/s>0$ and $W_0=0$. Hold the inner force fixed and set the perturbed flux to zero at both edges. Use perturbations that leave the total shell mass unchanged. These conditions isolate radial motion inside the shell. They are diagnostic boundary data and do not represent an absorbing horizon.

With $Y=\delta F$ one obtains $Y'=z^2s^2\delta D$, $Y_\tau=-z^2s^2D_0\delta W$ and
$$\frac{Y_{\tau\tau}}{s^2 D_0}=\left(\frac{Y'}{s^2}\right)'+\frac{z^2Y}{s^2},\qquad Y(1,\tau)=Y(2,\tau)=0.$$
Multiplying by $Y_\tau$ and integrating gives
$$E=\frac12\int_1^2\left[\frac{Y_\tau^2}{s^2D_0}+\frac{(Y')^2-z^2Y^2}{s^2}\right]\mathrm ds,\qquad
\frac{\mathrm dE}{\mathrm d\tau}=\left[\frac{Y_\tau Y'}{s^2}\right]_1^2=0.$$
For $Y=s g(s)\cos(\sqrt{\lambda}\,\tau)$ the spatial equation and the Dirichlet eigenvalue bounds are
$$-g''+(2/s^2-z^2)g=\lambda g/D_0,\qquad
\lambda_n\ge D_{\min}(n^2\pi^2+1/2-z^2),\qquad D_{\min}=\cos(z)/2.$$
Here $g(1)=g(2)=0$. The bound follows by the variational comparison with the Dirichlet Laplacian, using $2/s^2\ge1/2$ and $D_0\ge D_{\min}>0$ for this example. In particular $\lambda_1\ge4.75421$ and $\lambda_2>18$. The energy is positive for nontrivial perturbations and there is no growing radial mode in this closed linear control.

[Test6](test6_finite_branches_and_radial_evolution.py) integrates from $g(1)=0$, $g'(1)=1$ and solves $g(2)=0$ for $5<\lambda<9$. It gives $\lambda_1=6.89145374$ and period $2\pi t_a/\sqrt{\lambda_1}\simeq323,265$ yr. A second discretization on 256, 512 and 1024 intervals gives absolute eigenvalue differences of $8.33\times10^{-5}$, $2.08\times10^{-5}$ and $5.20\times10^{-6}$. The time integration reverses the density perturbation after half a period and recovers it after a full period. The amplitude is arbitrary within linear theory. The boundary conditions exclude net feeding by construction.

#### Perturbations of an already critical flow

For a complementary control return to the fixed Schwarzschild metric and frozen modulus of M13-3a. Use $y=r/r_g$, $\hat t=ct/r_g$, $b=0$, $\epsilon=2/y$ and $\Phi=4$. Linearizing the phase equation about this **inward** solution gives the radial operator with coefficients proportional to $y^2P_X[g^{ab}+(1-c_s^{-2})u^a u^b]$. For a radial phase perturbation $\pi$, set $\dot\pi=\partial_{\hat t}\pi$ and $\pi_y=\partial_y\pi$. Removing just a constant factor gives
$$\partial_{\hat t}[p(A\dot\pi+B\pi_y)]+\partial_y[p(B\dot\pi+C\pi_y)]=0,\quad
p=y^2\epsilon,\quad A=-\frac{f+y}{f^2},\quad B=\frac2f,\quad C=1-\frac6y.$$
The weight $p$ stays inside the derivatives. The characteristic speeds satisfy $A\lambda^2-2B\lambda+C=0$, with $B^2-AC=y+3$. The outgoing speed $C/(B+\sqrt{y+3})$ vanishes as $(y-6)/36$ at the sonic surface. Thus the outgoing travel time from that surface diverges.

The energy method for potential perturbations of spherical test accretion goes back to [Moncrief (1980), ApJ 235, 1038–1046, §III](https://doi.org/10.1086/157707). [Mach & Malec (2013), §IV, Eq. (9) and end of p. 4](https://arxiv.org/pdf/1309.1546#page=4) apply it with explicit outer data. At a finite outer radius they assume **both** $\partial_t\delta\psi=0$ and $\partial_r\delta\psi=0$. The perturbation value itself need not be fixed to zero by those derivative conditions.

For any fixed $y_o>6$, direct multiplication of our radial equation gives
$$E_{\rm ac}=\frac12\int_6^{y_o}p(-A\dot\pi^2+C\pi_y^2)\,\mathrm dy,\qquad
\partial_{\hat t}E_{\rm ac}=\left[p(B\dot\pi^2+C\dot\pi\,\pi_y)\right]_6^{y_o}.$$
Outside $y=6$, $A<0$ and $C>0$. Regularity at the sonic boundary gives $B=3$, $C=0$ and an energy contribution $-36\dot\pi(6)^2$ since $p(6)=12$.

<a id="acoustic-boundary"></a>

**Finite outer boundary used here.** For this module the sufficient condition is nonpositive outer work, $p\dot\pi(B\dot\pi+C\pi_y)|_{y_o}\le0$. This weaker condition follows from the displayed balance. It controls the energy but by itself does not select unique boundary data. To specify one open boundary put
$$d=\sqrt{B^2-AC}=\sqrt{y+3},\qquad
U_{\rm in,out}=\tfrac12\left(\dot\pi\ \pm\frac{B\dot\pi+C\pi_y}{d}\right),\qquad Z_o=p(y_o)d(y_o).$$
The plus sign denotes the characteristic entering the interval from outside. The outer work is $Z_o(U_{\rm in}^2-U_{\rm out}^2)$. Prescribing $U_{\rm in}(y_o,\hat t)=g(\hat t)$ gives the identity
$$E_{\rm ac}(T)+\int_0^T[36\dot\pi(6)^2+Z_o U_{\rm out}(y_o)^2]\,\mathrm d\hat t
=E_{\rm ac}(0)+Z_o\int_0^Tg^2\,\mathrm d\hat t.$$
In particular $g=0$ allows outgoing disturbances and implies nonincreasing energy. It is equivalent to $\dot\pi+\lambda_{\rm out}\pi_y=0$ there, with $\lambda_{\rm out}=C/(B+d)$. The result assumes a regular linear solution on the fixed critical background.

**Driven check.** For constant small $g$ and compatible initial data take $\pi=D\hat t+\phi(y)$. Regularity gives $p(BD+C\phi')=36D$, hence $\phi'=-2D(y-3)/(y-2)$. At $y_o$ the response is $D=2Z_o g/(Z_o+36)$ and $U_{\rm out}=D-g$. Thus $Z_o(g^2-U_{\rm out}^2)=36D^2$. [Test6](test6_finite_branches_and_radial_evolution.py) checks the boundary signs and this exact solution of the linear equation. This acoustic energy measures perturbations. The mass budget below uses the total stress tensor.

**What remains open.** The first control evolves perturbations of a static shell. The second assumes a critical background from the start. A transition calculation needs regular inner data, an exterior history for charge and energy supply and compatible initial phase, modulus and metric profiles. It must track the change of enclosed charge, the mass balance of §4.4 and any motion of the sonic surface. The listed times alone do not determine whether the transition occurs.

<a id="finite-stock"></a>

### 5.7. What can one finite shell add?

**An isolated energy supply smaller than the initial black hole mass in mass units cannot double that mass.** The inflow rate determines how rapidly the available energy can be transferred. To continue feeding after it is spent requires another source. Here the spherical mass balance of §4.4 relates the horizon, any energy stored inside the shell and replenishment at its outer edge.

#### Exact budget with a moving inner surface

Use the ingoing coordinates of §4.4, with $c=1$. Let $\mathcal B(v,R)=m(v,R)/G$ be the Misner–Sharp mass. In SI the conversion from geometrical length to mass is $c^2/G$. Take a smooth outer marginal sphere $R_H(v)$ where $R_H=2m(v,R_H)$ and $1-2m_{,R}|_H>0$. Its mass is $M_H=R_H/(2G)$. Assume an untrapped region $F\ge0$ from this sphere to a fixed outer radius $L$. These hypotheses specify a local horizon and do not require locating a global event horizon.

In addition to the time derivative in §4.4 the Einstein equations give $G^v{}_v=-2m_{,R}/R^2$. Thus
$$\partial_R\mathcal B=-4\pi R^2 T^v{}_v,\qquad
\partial_v\mathcal B=4\pi R^2 T^R{}_v,\qquad
\frac{\mathrm dM_H}{\mathrm dv}=
\frac{4\pi R_H^2 T^R{}_v|_H}{1-2m_{,R}|_H}.$$
The last formula follows by differentiating $R_H=2m(v,R_H)$ along the moving sphere. For the phase and modulus, substitution of the action in §3 gives
$$-T^v{}_v=XP_X-P+V(\varphi)+\tfrac12 F[P_X(\partial_R\theta)^2+(\partial_R\varphi)^2],\qquad
XP_X-P=\tfrac12 M^4\epsilon(1+\epsilon/2).$$
All terms are nonnegative on the branch $\epsilon\ge0$ with $\mathcal P_2>0$ and $V\ge0$. Require any other sources to have $-T^v{}_v\ge0$ as well. This gives the radial monotonicity used here, consistent with [Hayward, Proposition 5](https://arxiv.org/pdf/gr-qc/9408002#page=8). [Test4](test4_vacuum_transport_and_geometry.py) checks the curvature, stress and moving-surface identities.

The energy inventory in mass units on a slice of constant $v$ is $S(v)=\mathcal B(v,L)-M_H(v)\ge0$. Define the signed inward contribution through the **fixed** outer sphere by
$$N(v)=\mathcal B(v,L)-\mathcal B(v_i,L)
=\int_{v_i}^v4\pi L^2 T^R{}_v(\tilde v,L)\,\mathrm d\tilde v.$$
With $M_i=M_H(v_i)$ the exact identity and its immediate consequence are
$$M_H(v)-M_i=S_i+N(v)-S(v)\le S_i+N(v).$$
This argument uses the total spherical mass and remains valid for time-dependent fields under the stated assumptions. No fixed-background Killing vector is needed. With no net input and $S_i<M_i$, doubling is impossible. The condition must hold at **every** intermediate time. A later refill cannot supply an earlier deficit.

**Which energy is available?** If the quoted shell covers only $a\le R\le L$, split $S$ into $\mathcal B(v,L)-\mathcal B(v,a)$ and $\mathcal B(v,a)-M_H(v)$. The shell alone bounds the gain only if the interior store is not drawn down and other energy sources, including the modulus and ordinary matter, contribute no additional net gain. The phase can exchange energy with the modulus. A Newtonian density integral estimates available energy only at leading order. A stellar dynamical mass, the phase charge and the total mass difference have different definitions.

#### The 81.1–162.2 pc example

Use the critical-rate **normalization** of §5.5 at 8.5 eV. Let $q$ denote its initial shell fraction relative to $M_1$. In general the available fraction of $M_i$ in this example would be $q M_1/M_i$. Set $M_1=M_i=6.5\times10^9M_\odot$ as before and count only this shell as available at leading order. Neglect binding and kinetic corrections and assume complete conversion of the stock into central mass for the limiting case. Then
$$q=0.20650716,\qquad S_{\rm avail}=qM_i\simeq1.3423\times10^9M_\odot,\qquad
M_f\le(1+q)M_i\simeq7.8423\times10^9M_\odot$$
without replenishment or other gains. The assumed delivery of all of it maximizes the increase. The dynamics may leave some of it outside.

**Two rate prescriptions.** Write $t_0=1/(\kappa M_i)=243.590$ Myr for the initial critical growth time. The ratio $S_{\rm avail}/(\kappa M_i^2)=q t_0=50.303$ Myr is the transit time of the steady solution in §5.6. A genuinely steady shell receives the same flux that it passes inward. Cutting off the supply changes that solution.

Instead suppose the instantaneous rate follows $\dot M=\lambda(t)\kappa M^2$ with fixed $\kappa$, as in §5.1. Integrating until $M_f\le(1+q)M_i$ gives
$$\int\lambda(t)\,\mathrm dt=t_0(1-M_i/M_f)\le t_0\frac{q}{1+q}=41.693\ {\rm Myr}.$$
The right side is the full-rate time equivalent of the available energy. Elapsed time can be longer with intermittent or weaker feeding. The corresponding allowance for a doubling is $t_0/2=121.795$ Myr. Neither rate prescription computes when a real shell disappears.

#### What does the growth criterion require of replenishment?

Over the chosen future interval of 13.8 Gyr, at most a doubling means the **net gain of the hole** is at most $M_i$, including the initial stock it receives. For the exact balance this is $N_f\le M_i-S_i+S_f$. Gross throughput may exceed this value if part leaves again. Material still stored outside also reduces the amount delivered. A frequency estimate requires the mass supplied and the fraction retained at each refill.

| Final state, with no other gains | Minimum additional net input needed to reach $2M_i$ |
|---|---:|
| Initial shell fully spent, no available stock left | $(1-q)M_i=0.79349M_i$ |
| Same absolute stock as initially | $M_i$ |
| Same fraction $q$ of the new central mass | $(1+q)M_i$ |

In the first row a doubling needs $5.158\times10^9M_\odot$ of additional net input, averaging $0.374M_\odot/{\rm yr}$ over the chosen interval. Count each refill in units of the **initial** shell. The threshold is $1/q=4.84245$ such units in total, including the initial unit. This leaves **3.84245 additional units**, about 0.278 equivalent refills per Gyr if averaged over the entire interval. With only fully delivered equal parcels, three full refills after the initial shell stay below a doubling and a fourth full refill exceeds it. The count gives no recurrence period. [Test5](test5_mass_history_and_m87.py) integrates the separate depletion episodes with the updated mass and checks that a partial final refill reaches the doubling exposure exactly.

**If a shell must remain.** Suppose the final state again meets the [conserved subsonic comparison](#conserved-bound) on the same interval with the same coefficients and $M_{1,f}\ge M_f$. At this order it must retain at least $q_0 M_f$ with $q_0=0.04898274$. With the same assumptions on other stores, zero replenishment then gives $M_f/M_i\le(1+q)/(1+q_0)=1.15017$. Doubling while retaining at least that minimum requires additional net input of at least $(1+2q_0-q)M_i=0.89146 M_i$. This is an endpoint condition. No stationary evolution between the two endpoints has been assumed.

**Continuous replenishment during one active episode.** For a second illustration, direct the 350 km/s trial throughput of §5.1 into the store while the hole receives $\kappa M^2$. Use $\dot N=\eta\kappa M^2$ with $\eta=0.069375$ throughout that episode. Do not count the incoming supply a second time as direct growth. With all available energy spent, $(1-\eta)(M_f-M_i)=qM_i$. This gives $M_f/M_i=1.22190$ and 44.237 Myr of full-rate feeding. Doubling in a single such episode requires $\eta\ge1-q$. A store receiving input between active intervals can have a different history. These are energy balances for prescribed flows. The coupled evolution must determine whether they can occur.

#### A separate static inventory

For the formal static point-source family of §5.4 with no stars, take the first zero at $L$, $x=kL\in(0,\pi)$ and $B=-\cot x$. Then
$$\frac{M_{\rm sub}(<L)}{M_\star}=\frac{x/\sin x-1}{\beta}.$$
For $C_2=0$, $x=\pi/2$, and at 8.5 eV and $\beta=1.005$ this gives $L=337.747$ pc and a fraction **0.56796**. The fraction increases with $x$ since $(\sin x-x\cos x)'=x\sin x>0$ and the numerator of the derivative vanishes at zero. It reaches one at $L\simeq408.18$ pc in a different member of this formal family. Thus 56.80% is specific to the chosen integration constant. The calculation extrapolates the Newtonian profile to the origin. It has zero current, no regular continuation to an absorbing horizon on this branch and no established outer matching. Its mass cannot be added to the moving example or the critical inventory of §5.2.

<a id="rolling-modulus"></a>

## 6. M13-8. Local equilibrium near the cosmological modulus

### 6.1. Can a nonzero constant replace the module 12 vacuum?

Use $c=1$, $x=\varphi/M_{\rm Pl}$, $\sigma=\rho_{\rm sub}-3P_{\rm sub}$ and $\rho_{\rm crit}=3M_{\rm Pl}^2H_0^2$. The signed equation residual is
$$\mathcal F=\Box x-m_q^2x-\alpha_q\sigma/M_{\rm Pl}^2.$$
For the same archived point as §3, $m_q/H_0=0.91096593$. Freezing $x=x_0=2.179880$ gives $\mathcal F/H_0^2=-1.80899$ for $\epsilon=0$ and $-1.76891$ if the homogeneous phase trace is inserted. The trace needed to cancel the slope would be $11.61362\rho_{\rm crit}$, about 45.13 times the sampled phase trace. Such a cancellation would leave stress in the metric. Even at $\epsilon=0$ the already present modulus potential gives $V/\rho_{\rm crit}=(m_q x_0/H_0)^2/6=0.65723$. **A frozen nonzero modulus does not give the exact Schwarzschild equilibrium of module 12.**

Write $w_{\rm sub,0}=P_{\rm sub,0}/\rho_{\rm sub,0}=\epsilon_0/(4+3\epsilon_0)$ for the archived sample. The stored exchange ratio $0.02394488445=\alpha_q(\dot x_0/H_0)(1-3w_{\rm sub,0})$ gives $q=\dot x_0=-0.461174H_0$. The homogeneous modulus equation gives $a_x=\ddot x_0=-0.385386H_0^2$. These are cosmic proper-time derivatives. At the sampled epoch the linear changes over a year would be $\Delta x=-3.20\times10^{-11}$ and $\Delta\ln M=1.66\times10^{-12}$. The potential curvature scale at 1 AU is $(V/\rho_{\rm crit})(H_0R/c)^2\simeq7.92\times10^{-31}$. These small numbers motivate a local expansion. They do not eliminate the order-$H_0^2$ source in the equations.

### 6.2. Zero phase charge with an evolving modulus

In the spherical metric $-N^2\mathrm dT^2+h_{RR}(\mathrm dR+\beta^R\mathrm dT)^2+R^2\mathrm d\Omega^2$, the future root of $X=X_0(x)$ is
$$\partial_T\theta=\beta^R\partial_R\theta+N\sqrt{2X_0(x)+h^{RR}(\partial_R\theta)^2},\qquad h^{RR}=1/h_{RR}.$$
On a smooth local solution of this first-order equation $P=P_X=P_{,x}=0$ exactly. The modulus and ordinary matter still gravitate. Up to characteristic crossings this constrains the phase without requiring a constant modulus. It gives no source of positive phase charge. The data in §4.3, which included $x=x'=0$ at the inner edge, differ from these data.

**Leading exterior solution.** On a fixed Schwarzschild patch write $r_s=2m$, $f=1-r_s/R$, $x=x_0+qU+O(H_0^2)$, $U=t+h(R)$. Count $q,m_q$ as first order in $H_0$ at fixed radii and times. The first-order equation $\Box U=0$ gives $R^2 f h'=C$.

- A regular static stellar interior with no first-order source fixes $C=0$ by the regular central flux condition. The leading exterior solution is $U=t$. No PG phase extension through the stellar centre is assumed.
- For a black hole use advanced time $v=t+R+r_s\ln(R/r_s-1)$. Regularity at the future horizon fixes $C=r_s^2$ and $U=v-R-r_s\ln(R/r_s)$, the local profile of [Jacobson, Eqs. 2.3–2.5](https://arxiv.org/pdf/astro-ph/9905303#page=2). For the canonical modulus alone the first nonzero mass flux in §4.4 gives $\partial_v m=2m^2q^2$ at this order. This is distinct from the finite-excitation critical current.

To check the phase at first order put $w_0=\sqrt{2m/R}$, $U=T+H(R)$ in the ingoing PG chart, $H'=(C/R^2-w_0)/f$. Then
$$\frac{\theta}{\sqrt{2X_0(x_0)}}=T+\alpha_q q\,[T^2/2+F_1(R)]+O(H_0^2),\qquad F_1'=-H/w_0$$
gives $\delta\epsilon=0$ through first order. For exact zero charge the full first-order-in-time constraint above must be enforced. A small residual multiplied by $M^4$ need not be negligible.

**Quadratic scalar check.** Impose the sampled temporal curvature as a trial exterior datum and let
$$x=x_0+qU+\tfrac12 a_x U^2+Y(R),\qquad
(R^2 f Y')'=R^2(m_q^2x_0+a_x K),\qquad K=-(\nabla U)^2=\frac{1-C^2/R^4}{f}.$$
For the star $K=1/f$ and the radial integration constant depends on the interior. For the black hole $K=1+r_s/R+(r_s/R)^2+(r_s/R)^3$, so regularity fixes $Y'_h=r_s(m_q^2 x_0+4a_x)$. The residual of the zero-current modulus equation on the fixed patch reduces to $-m_q^2(x-x_0)=O(H_0^3)$. At $R\gg r_s$ the particular term $(m_q^2 x_0+a_x)R^2/6$ is about $2.86\times10^{-31}$ at 1 AU. This term excludes unknown homogeneous and matching data. The metric response at order $H_0^2$, mixed stability and matching to the **nonzero** cosmological phase density remain open.

## 7. Scope of the results

[The audit](audit.md) separates conditional obstructions, mass histories and local approximations. Full dynamical matching requires compatible initial phase charge, interior and exterior modulus data and metric constraints. The evolution must recover the zero-current control, conserve charge including boundary flux and satisfy the spherical mass balance. The M87* environment, the solar retention fraction and the full cosmological history cannot be inferred from the trial profiles alone.
