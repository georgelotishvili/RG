# Module 12 (G-0) — Scientific audit

**Revision 2026-12-19.** The [derivation](derivation.md) establishes a conditional local result. In the parity-even quadratic pure-tetrad class, hypothesis H4 requiring orientation independence of the field equations at fixed zero teleparallel spin connection selects TEGR. The metric exterior satisfies $D=\alpha$. RefG v6 admits an exact zero-excitation Schwarzschild solution. Full G-0 remains **OPEN**.

## 1. Scope and criteria

H1–H3 specify the baseline coframe theory. H4 adds orientation independence for TEGR selection. We relax H4 when testing detunings and carry the H2 matter coupling into the alternative models. Matter sees $g_{\mu\nu}=\eta_{ab}e^a{}_\mu e^b{}_\nu$ with the Levi-Civita spin connection for Dirac fields. The perturbation equations use Minkowski signature $(-,+,+,+)$, $c=\hbar=1$ and nonzero spatial wave number. A stationary calibration uses the same physical stress and measured $G_N$. The source test for each candidate assumes a nonzero static Fourier component of pressureless matter.

A mathematical **PASS** requires the identities on the stated domain, correct limiting behavior and the numerical checks in Section 3. A negative propagating kinetic coefficient, unbounded reduced Hamiltonian or inconsistency for an ordinary static source is a **FAIL** of the corresponding test. A script succeeds when it detects an expected failure. **OPEN** denotes a question requiring additional physics or a different calculation. No joint likelihood or observational pass is claimed here.

## 2. Candidate comparison

| Candidate | Result within the stated model | Status |
|---|---|---|
| A. Lapse-only optical model, $B=1$ | The spatial metric has zero first-order potential, so $\gamma=0$ with a nonzero Newtonian lapse. | FAIL of the weak-field diagnostic |
| B. Exponential exterior $A=e^{-m/r}$, $B=1/A$ | Module 12 tests only the shell relation, $D-\alpha=-m^2/(2r^2)+O((m/r)^3)$. In the historical scalar-charged Family B, like unit charges give $G_{ab}/G=1-\alpha_a\alpha_b=0$ in the [Module 02 two-body test](../02_gravitational_waves_and_pulsars/derivation.md). [Module 03](../03_black_holes_and_bounce/derivation.md) records a separate geometric shift of $+4.627\%$ in $b_{\rm crit}$. | FAIL of the shell equality here. Historical Family B REJECTED under the stated two-body assumptions. |
| C. Smooth integrable coframe with nonzero determinant | The operational metric is a local pullback of Minkowski. All curvature components vanish. | FAIL for a gravitational tidal field |
| D. Quadratic nonmetricity in coincident gauge | Linear full diffeomorphisms fix the STEGR form. For transverse diffeomorphisms the vacuum and ordinary matter tests differ as detailed below. | PASS for the STEGR linear response. Weyl point FAIL under H2 |
| E. Bulk detuning, $\delta_a=0$ | Type 3 has positive linear scalar energy for $\delta_v<0$ and $\delta_v>2/3$. Type 8 at $2/3$ has two tensor modes in vacuum and requires $\rho_s=0$ for static dust. | Type 3 conditional on weak-field and nonlinear tests. Type 8 FAIL for a static source |
| F. Axial detuning, $\delta_v=0,\ \delta_a<0$ | Type 2 has two tensors and one axial pseudoscalar. The indicated spherical tetrad has $a_\mu=0$. Calibrated linear frame dragging agrees with GR. | PASS in these regimes. Nonlinear viability OPEN |
| G. Scalar boundary coupling | The static radial map to $\delta_v=-\xi^2$ assumes $V=0$, $Q=0$ and an isolated scalar sector. A finite mass changes the response. | PASS for that reduction. Dynamical solutions OPEN |
| H. TEGR with the RefG v6 phase and modulus | Orientation independence fixes the ratio $4:-4:9$. The PG equilibrium solves the coupled equations with $\epsilon=\varphi=0$. | PASS for the vacuum solution. Stability and cosmic matching OPEN |

### Linear constraints and sources

- **NGR vectors.** For $\delta_a\delta_v\ne0$ both Hamiltonian blocks have determinant $-1/4$ at $k\ne0$. The separate case $\delta_a=9/2$ has a multiplier enforcing $\dot h_{31}=\partial_z h_{01}$ and $p_{31}=-\partial_z h_{10}$. Its energy remains unbounded. The surviving vacuum sectors agree with [Bahamonde et al.](https://arxiv.org/abs/2404.02972).
- **Stationary current.** With lower-index physical stress and action divided by $M_{\rm Pl}^2$, $J=-2T_{01}^{\rm phys}/M_{\rm Pl}^2$ and $s_{01}=-J/(2k^2)$. At $\delta_a=0$ the stationary $b_{01}$ equation is identically zero. The [Newtonian calibration](https://arxiv.org/pdf/1907.08178#page=8) gives a response relative to GR of $(1+\gamma)/2$. The checks give 1 at $\delta_v=0$ and $5/6$ at $\delta_v=-1$.
- **Nonmetricity.** Put $C=12q_5^2+4q_5+1-8q_3$, $U=2q_5+1$ at $q_1=-1/4,\ q_2+q_4=1/2$. The vacuum trace propagates with positive energy for $C>0$, with a static ratio $(C-U^2)/(C+U^2)$. On $C=0$ the null projection requires $U\rho_s=0$. The Weyl point $(q_5,q_3)=(-1/4,3/32)$ fails, while STEGR $(-1/2,1/4)$ admits the GR potentials. Changing the [source coupling](https://arxiv.org/pdf/hep-th/0606019#page=28) would change the test. The [nonlinear TDiff slice](https://arxiv.org/pdf/2406.19355#page=3) fixes $q_2=1/2$ and $q_4=0$ individually.
- **Scalar alternative.** The radial equation is $Q'=r^2AB^3V_{,\varphi}$. For $V=m_q^2\varphi^2/2$ the static standalone response is $[(1+\xi^2)k^2+m_q^2]/[(1+2\xi^2)k^2+m_q^2]$. The antisymmetric equation in a time-dependent metric involves both $\partial_t(B^2)\partial_rG$ and $\partial_r(B^2)\partial_tG$. Their cancellation at $G\propto B^2$ checks one constraint, with the full solution still open.

### Measurement and horizon limits

[Bertotti, Iess & Tortora, Nature 425, 374–376 (2003)](https://doi.org/10.1038/nature01997) report $\gamma-1=(2.1\pm2.3)\times10^{-5}$. The lower comparison edge is two reported uncertainties below the central value. In long-range unscreened PPN this gives $|\delta_v|\le1/39998$ on the negative branch and $|\xi|\le1/\sqrt{39998}$ in the corresponding massless scalar case. The positive Type 3 range gives $1-\gamma>1/2$. Screening or a breakdown of the weak-field expansion would require a different forward model.

The curvature singularity statement applies to the diagonal static branch with $-2<\delta_v<0$. The geometric critical impact parameter assumes null geodesics of its metric. An EHT comparison requires additional absorption, emission and imaging assumptions. At the TEGR point the Schwarzschild metric and the freely falling PG tetrad have finite invariants at $R=2m$.

## 3. Reproduction and precision

The checks below use Python 3.10.6, NumPy 1.24.3 and SymPy 1.13.3. Run from this directory. The scripts refuse optimized mode because it disables assertions.

```powershell
Get-ChildItem -File -Path 'test*.py','verify*.py' | Sort-Object Name | ForEach-Object {
    python -B -X utf8 -W error $_.FullName
    if ($LASTEXITCODE -ne 0) { throw "Verification failed in $($_.Name)" }
}
```

The nine standard scripts and the separate mutation runner finished with exit code 0. File fingerprints below are the first twelve hexadecimal digits of SHA-256.

| Script | Coverage | SHA-256 prefix |
|---|---|---|
| [test1](test1_coframe_elasticity_spectrum.py) | 24-component torsion and the 16-component scalar, vector and tensor decomposition | `D4558BF06D64` |
| [test2](test2_exact_healthy_branches_and_spherical.py) | Sourced Newtonian calibration, spherical roots and the third radial equation | `5E7209DBBD32` |
| [test3](test3_scalar_coframe_and_nonmetricity.py) | Massive response, full linear TDiff plane and traceful source test | `2051549FC586` |
| [test4](test4_scalar_boundary_radial.py) | Radial action, potential source and the zero-charge reduction | `F2E44A6EA9AE` |
| [test5](test5_complete_G0_proofs.py) | Vector constraints, rotating stress, curvature, null orbits, shell law and radial boost | `B5D90DFE3465` |
| [verify_G0](verify_G0.py) | Four-dimensional curvature, all seven theorem checks and the coupled PG vacuum | `B50958AF3818` |
| [verify_hamiltonian_and_asymptotics](verify_hamiltonian_and_asymptotics.py) | Exceptional Hamiltonian, asymptotic coefficient, normalization and operator checks | `4C863270A1CC` |
| [verify_radial_boost_and_tdiff](verify_radial_boost_and_tdiff.py) | Independent radial variation, Weyl source projection and time-dependent boost | `6000612C8DAA` |
| [verify_type8_and_pg_horizon](verify_type8_and_pg_horizon.py) | Sourced Type 8 obstruction, static poles and regular PG torsion | `81FE0BDCC2AE` |
| [run_mutation_checks](run_mutation_checks.py) | Optional runner for six in-memory negative controls | `535822E8552B` |

**Numerical criteria.** At $m=1.3$, $s_1=10^{-5}$, $\delta_v=-0.001,-0.05,-0.2,-0.5$, the largest relative difference between the full Kretschmann scalar and its leading asymptotic expression was $8.89\times10^{-6}$, below $10^{-5}$. These four checks sample the asymptotic regime at fixed detuning. The divergence for the open interval follows from the analytic coefficient and exponent. The photon-orbit bisection checks $0<m/r<p_e$, a log-derivative residual below $10^{-13}$ and absolute agreement of the impact-parameter ratios within $6\times10^{-9}$ of the tabulated values in test5.

**Regression checks.** Run the six negative controls from this directory with

```powershell
python -B -X utf8 -W error run_mutation_checks.py
```

The runner first checks the unmodified source of each of the four affected scripts. It then changes one expression at a time in memory. Each case must fail at its designated assertion. A missing substitution site, an unrelated exception or a surviving change fails the run. The scripts on disk remain unchanged.

In six separate in-memory runs we removed the standalone scalar mass, removed the static dust source, dropped the potential from the radial reduction, changed the normalization of the rotating current, added a quadratic term for the exceptional multiplier, or froze the time dependence of the spatial metric. Each triggered the expected assertion (6/6). The boost test includes separate nonzero probes with $(B,G)=(1+t,r)$ and $(1+r,t)$ in dimensionless test coordinates. These isolate the two derivatives before testing their cancellation.

## 4. Revision history and interpretation

Earlier checks corrected the axial normalization, the vector determinant sign, the factor of four in the curvature invariant and the radial boost on the proper Cartesian tetrad. They established the independent radial equation, the Type 8 obstruction and the role of Type 2 in the shell test. This revision supersedes the previous universal frame-dragging claim, the vacuum-only classification of the Weyl point and the unrestricted scalar reduction. It also replaces the static-only boost inference, removes an unsupported scalar-tensor coupling bound and aligns the numerical thresholds with the tests.

The local contribution to the Three-Observer model is the derivation of $D=\alpha$ from the H3 action with H4 imposed for the TEGR choice and the calculation of its departure under bulk detuning. The TEGR identity, the [static spherical solutions](https://arxiv.org/abs/2305.03420) and the linear perturbation classifications have prior literature. The equivalence to the Einstein–Hilbert bulk equations preserves the v6 cosmological equations under H2. The microscopic origin of the coframe moduli, matter and inertia still requires a model.

At zero excitation the time kinetic coefficient stays positive and the sound speed vanishes. The one-sided $\Lambda_3\propto\epsilon^{7/8}$ estimate concerns one cubic operator at fixed $M$ as in `v6/theory.tex`. The full unitarity scale, nonlinear stability and a global solution joining the vacuum to a finite reservoir remain **OPEN**. [Module 13](../13_tdiff_and_local_cosmic_matching/derivation.md) addresses finite-density branches. Its static bounds require their own boundary conditions. Galactic dynamics and the wider G-0 program remain **OPEN**.

**Boundary data for reuse.** In H of the table above, free fall with zero current is an exact equilibrium. Changing the boundary value of the modulus or supplying phase charge changes the problem. [M13-6](../13_tdiff_and_local_cosmic_matching/derivation.md#m13-6) gives necessary conditions and a conditional obstruction for a static join. It also tests the first-order phase transport equation. The full stability and evolution questions remain open. [M13-8](../13_tdiff_and_local_cosmic_matching/derivation.md#rolling-modulus) tests why freezing a nonzero cosmological modulus fails and separates the rolling zero-current solution from the exact equilibrium.
