# Work 3 Cosmology and LSS Ledger

## Operational cosmology integration — 2026-10-29

The current operational-cosmology calculation is maintained in
`Operational_Cosmology/`. It consolidates the scale reconstruction, cold-phase
current, reaction-clock invariance, acoustic and growth calculations, and
stellar/assembly chronometry in one reproducible working package.

### Current equations and results

The homogeneous operational geometry uses `A=a_F/p`, `dτ=p dt`, and
`1+z=A^(-1)`, with `p=sqrt(P_F/P_F0)` and present scales normalized to one.
The same conserved phase charge has densities related by
`nHat_C,op=p^3 nHat_C,F`. The vacuum-free cold branch has
`rho_C=mu_C,0 n_C,op`, `P_C=0`, and zero rest-frame sound speed and scalar
anisotropic stress. Its homogeneous and linear-scalar source is pressureless
matter in the operational Einstein equations.

The canonical closure `nHat_C,F=p^2` belongs to the comparison family
`nHat_C,F=p^q`, `q>0`. Charge conservation gives

```text
p = A^[-3/(q+3)],       a_F = A^[q/(q+3)],
nHat_C,F = A^[-3q/(q+3)],
nHat_C,op = p^(q+3) = A^(-3).
```

At fixed operational actions, dimensionless couplings, present densities and
initial conditions, the background and cold linear-scalar evolution share
this operational dilution for all `q>0`. The canonical `q=2` case retains
`nHat_C,F=P_F/P_F0`; the general family is a constitutive comparison.

For a local reaction of order `m>=1`, the volume and clock conversion is

```text
lambda_m,F,t = p^[3(m-1)+1] lambda_m,op,τ,
n_F = p^(-3) n_op,
lambda_m,F,t n_F^(m-1) / (p A H_A)
    = lambda_m,op,τ n_op^(m-1) / (A H_A).
```

Thus abundance evolution with respect to `A` is coframe invariant. The
Born weak-rate and reduced deuterium-destruction integrations verify this
identity numerically. Their specified inputs give `2X_n=0.253173/0.253303`
for neutron lifetimes `877.75/878.4 s`, and reduced-system `D/H=1.8250e-5`.
These quantities describe the named kinetic systems; the earlier V1 abundance
benchmark is retained in its historical report.

The current acoustic calculation gives `r_s(z_*)=144.449 Mpc`,
`r_d=147.109 Mpc`, and peak estimates `(220.66,536.84,814.00)` from the
Doran–Lilley phase prescription. The growth expansion is
`f=1-(6/11)e-(270/2057)e^2+O(e^3)` and
`gamma=6/11+(15/2057)e+O(e^2)`, where `e=1-Omega_m`.
The six-point RSD comparison has `chi2=7.163` with the BOSS covariance
block (`7.096` in the diagonal comparison); the other listed measurements
use the independent-error prescription recorded in the numerical ledger.

### Clock dictionary and observational test

For the canonical reconstruction and the package's fiducial background:

| Quantity | Definition | Present value |
|---|---|---:|
| Operational proper age | `Delta_tau=integral dA/(A H_A)` | 13.7965 Gyr |
| Foundation coordinate age | `Delta_t=integral dA/(p A H_A)` | 9.3632 Gyr |
| Gas-processing upper-envelope time | `tau_eff(beta_asm=1)=integral p dτ` | 24.580 Gyr |

Stellar aging is parameterized by `dτ_stel=p^beta_stel dτ`, with
`beta_stel=0` on the universal local-clock branch. Halo gas depletion uses
its own effective exponent `beta_asm`. The two clocks have separate
observational roles. The fixed-background 20-point stellar-clock fit gives
`beta_stel=-0.025 +/- 0.113`; the joint CC–BAO test below also fits the
expansion shape and normalization.

Radial BAO and stellar chronometry at a common redshift give

```text
Q(z) = H_CC(z) D_H(z)/r_d = (c0/r_d)(1+z)^(-kappa),
kappa = 3 beta_stel/(q+3).
```

The logarithmic slope removes the constant ruler/calibration normalization.
For matched-redshift log data `y=a*1-kappa*x`, `x=ln(1+z)`, and positive
definite total covariance `C`, define

```text
W = C^(-1),
P = W-W*1*(1^T*W*1)^(-1)*1^T*W,
kappa_hat = -(x^T*P*y)/(x^T*P*x),
Var(kappa_hat) = 1/(x^T*P*x).
```

The observed 20 CC and four radial BAO measurements occupy different redshift
grids. Their working implementation fits them in native measurement space
with a positive quadratic reconstruction of `ln H_CC`, free normalizations,
and profile-likelihood intervals; linear and cubic reconstructions supply
the recorded sensitivity comparison. The BAO sample uses DR12 `z=0.38,0.51`
and DR16 `z=0.698,1.48`, with the released marginal radial covariance.
The 20 CC errors use the frozen diagonal compilation. This data model yields

```text
kappa_hat = 0.104 (+0.215, -0.205),       95% interval [-0.288,0.536],
beta_stel_hat(q=2) = 0.173 (+0.359, -0.341),
chi2_min / nominal_dof = 8.739 / 19,
Delta_chi2(kappa=0) = 0.251.
```

The fitted interval includes the universal operational clock. The measured
combination is `kappa`; converting it to `beta_stel` specifies `q`.

### Reproduction and integration record

- Working sources: [background, kinetics, acoustics and growth](Operational_Cosmology/generate_ijmpd_figures_and_verify.py),
  [q-family, reaction orders and GLS](Operational_Cosmology/verify_relative_clock_test.py),
  [observed relative-clock fit](Operational_Cosmology/fit_relative_clock_observations.py).
- Numerical records: [main ledger](Operational_Cosmology/verification_summary.json),
  [symbolic/GLS ledger](Operational_Cosmology/relative_clock_test_summary.json),
  [observational inputs and covariance](Operational_Cosmology/relative_clock_observational_inputs.json),
  [fit results](Operational_Cosmology/relative_clock_observations.json).
- Provenance: these seven files import the reviewed IJMPD computational package
  on 2026-10-29. The three programs and frozen observational input retain their
  byte hashes; the three result ledgers retain identical JSON content with
  normalized line endings. The JSON ledgers retain
  script hashes, input sources, data hashes and numerical assumptions.
  Future development belongs in this working package; the article snapshot
  remains fixed.
- Integration claim: `W3_OPERATIONAL_COSMOLOGY_INTEGRATION_2026_10_29`;
  mathematical scope is homogeneous expansion, cold linear-scalar evolution,
  common-coframe reactions and the stated clock estimators. Exact identities,
  numerical regressions and observational fit compatibility retain their
  respective evidence types in the ledgers.
- Acceptance: working-source hashes match the imported ledgers; the q/m/GLS
  regression and observational fit reproduce their stored results; equations,
  clock definitions and current numerical summaries agree across the working
  reports and both intuitive texts. A mismatch fails the integration check.
- The earlier BBN/JWST and BAO/CMB/LSS reports retain their original results
  under `Historical V1 record`, preceded by the current interpretation and
  numerical replacements. Their legacy verifiers identify historical reruns.
- Integration verification on 2026-10-29 reproduced 632 stored symbolic and
  numerical values across the six main calculation sections, passed the
  13 q/m/GLS checks (including 216 synthetic recoveries), and passed the
  10 observational-fit checks with the stored profile intervals reproduced.
  Source and frozen-input hashes match; the three result ledgers match as
  parsed JSON objects.

Run from `Operational_Cosmology/`:

```text
python -B verify_relative_clock_test.py
python -B fit_relative_clock_observations.py
python -B generate_ijmpd_figures_and_verify.py
```

The first two commands check the working package without writing outputs.
The third regenerates its main ledger and three figures in that same working
directory. The IJMPD article directory is outside every output path.

The following W3-40–W3-55 sections preserve the development contracts and
their original scope; the current consolidated results are recorded above.

## Covariant-medium integration boundary

The author's static clock--material-label--`H` action is now registered in
[W3-92](../Strong_Field/W3-92_Covariant_Medium_Integration/FORMAL_COVARIANT_MEDIUM_INTEGRATION.md)
and the [formal compatibility ledger](../Lagrangian_Formulation/RefG_Formal_Proof.md#10-covariant-medium-strong-field-realization-and-compatibility-ledger).
The cosmological and CMB closures below retain their own frozen source and
field-content premises. On a homogeneous clock-aligned background the
article's projected `H` gradient vanishes, but its algebraic medium response
and linear perturbations still require a source-matching calculation.
Consequently the static exterior relation `p=exp(-H)` is not inserted into
the cosmological equations as a derived universal identification, and the
article does not automatically inherit the W3-62/W3-63 CMB handoff.

Use W3-62's volume distinction throughout cosmological specialization:
`a_F` and `n_C,F` describe the foundation measure, whereas `A=a_F/p` and
`n_C,op` describe the operational coframe and proper current density.
Normalized densities obey `nHat_C,op=p^3 nHat_C,F=A^(-3)`; the foundation
relation is `eta_F a_F^3=1`. These are two representations of one charge,
not additional sources. The established selected map `p=A^(-3/5)` is
unchanged by the static-action integration.

## Foundational development record (W3-40–W3-50)

W3-40 supplies the reduced scale dictionary for the cosmology branch. Its
fixed comoving link count and growing foundation link length define a selected
latent representation of relaxation. W3-46 supplies an upstream post-Genesis
constitutive picture: overlapping phase-locked oscillon traces are accompanied
by lower background tension/pressure and lower coherent participation.
Whether this operational drawdown is a literal microscopic energy transfer
remains open. Foundation-node geometry, separation, and count have no
foundation-independent measurement standard; `a` remains the hidden
geometric coordinate of the selected branch.
The directly accessible material response is

```text
p^2 = P_F/P_F0
```

and translates the pressure fall into contraction of the material scale-and-
cadence factor. The selected foundation branch has a real latent increase of
`a`, while internal observations access the history only through `A=a/p`.
The pressure-controlled material response is the internal reading of the same
relaxation, not a second effect added to foundation expansion. The observable
ratio does not separately identify `a` and `p`.

W3-40 passes the exact scale dictionary, linked sign/rate identities, and the
`A`-only non-identifiability check. It freezes `dP_F/da<0` as the selected
constitutive sign. W3-46 re-scopes the older primary-driver wording: `a` is
the root only inside the reduced `(a,P_F,p,A)` parametrization. The latent
`a` coordinate and the pressure readout encode one resonance-driven
foundation reconfiguration; internal observations determine neither one
separately. W3-40 does not derive the law `P_F(a)`. At that gate,
the foundation energy balance, complete histories `a(t)`, `P_F(t)`, and
`p(t)`, photon--atomic map, `H_CC(z)`, `D_L(z)`, CMB/BBN calculation,
and JWST growth model therefore remain open.

W3-41 is the constitutive-interface child of W3-40. It derives the exact
`E_F`--`Pi_F` mechanical-stress dictionary and proves a reconstruction
nonselection theorem: the interface admits an entire functional family and
therefore selects no physical `P_F(a)`, `kappa(a)`, or exponent. The identity
`P_F=Pi_F` is only a candidate mechanical bridge in that gate and is not
used by the selected density closure below. The cell-volume law and
one-coordinate state reduction are assumptions at W3-41.

W3-42 is the state-space and volume-map child. It derives the exact
conditional theorem

```text
mathcal_V/mathcal_V_0 = det(F)
F=a I_d  =>  mathcal_V=mathcal_V_0 a^d
```

and recovers the W3-41 cubic dictionary at `d=3`. Its constructive witnesses
prove that the existing foundation account selects neither physical
dimension, measure, isotropy, nor a one-coordinate homogeneous state:

- three equal link lengths can have a changing angle and a noncubic volume;
- one fixed graph supports measures scaling as `a^0`, `a^1`, and `a^3`;
- a trace-free shape coordinate can survive behind the same cubic volume;
- activated volume also depends on the independently open active-cell
  measure.

For the present cosmology objective, the observed homogeneous-isotropic
`d=3` geometry is retained as an explicit effective input. A microscopic
derivation of dimension and topology is a separate research program and is
not an automatic next stage.

W3-43 is the current ideal-observable child. On the explicitly selected
minimally coupled Maxwell, universal local atomic-frequency, transparent,
photon-number-conserving branch, it closes the photon--atomic redshift,
arrival-time, and geometric-distance map. It does not close the microscopic
photon or atomic sectors, a stellar-population clock, a supernova source
model, numerical calibration, or any observational test.

W3-44 is its bounded numerical and identifiability regression child. It
checks the RefG `A`-domain and matched flat-LCDM `z`-domain implementations
against each other without reading a catalogue or fitting a parameter. It
closes an implementation-equivalence gate, not an observational one.

W3-45 is the current conditional interface from an active-phase energy
offset to the single `Lambda` already present in the Einstein--Hilbert
action. It shows exactly when such an offset has vacuum stress and how it
renames the existing geometric term without adding a second source. It does
not derive the active-phase potential, the value of the offset, a vanishing
bare term, Genesis matching, radiative stability, or the numerical value of
`Lambda`. Its separate energy, pressure, cadence, and geometry symbols mark
different mathematical readouts; they do not postulate independent physical
substances.

W3-46 records the author-selected post-Genesis constitutive skeleton. The
hidden compressional coordinate `eta_F` tracks distinguishable coherent
participation, while `J_R` labels one selected foundation-wave carrier with
a stationary source-locked component and a freely propagating radiative
component. The stationary component has zero net outward radiative energy
flux; the radiative component has a tensorial operational readout only on the
conditional low-energy Einstein--Hilbert branch. Oscillon-trace overlap
accompanies lower mean tension/pressure, while decreasing `p` weakens later
locked coupling and slows further relaxation. Local gradients and the
homogeneous mean are two regimes of one foundation state. W3-46 adds no
observable factor, source term, fitted freedom, or `Lambda`; quantitative
evolution and microscopic energy transfer remain open.

W3-47 closes the minimum conditional homogeneous kernel selected by that
skeleton. With `P_F/P_F0=eta_F`, `c_lock=p=sqrt(eta_F)`, the inherited cubic
closure, and the flat expanding operational branch, it derives

```text
a=eta_F^(-1/3),  A=eta_F^(-5/6),
eta_F'=-(6/5) H_A eta_F.
```

No independent decay scale or fitted function is introduced. On `H_A>0`,
the physical interior has no positive fixed point; `eta_F=0` is only a
one-sided asymptotic boundary. The accompanying three-bin foundation ledger
is a declared conditional bookkeeping partition: antisymmetric internal
transfers cancel exactly, but microscopic densities, currents,
normalizations, transfer laws, and completeness remain underived.

W3-48 isolates the exact bridge required to connect one-oscillon
microdynamics to this homogeneous kernel. Under the diagnostic candidate
identification Q_C/Q_C0=eta_F a^3, a coherent-participation charge with
normalized net rate Gamma_C gives
eta_F'/eta_F=-(6/5)H_A+(2/5)Gamma_C. Thus the W3-47 law is exactly equivalent
to a vanishing net balance of coherent-charge production minus outward
relative boundary flux within the frozen scale dictionary. The current
Work-3 foundation does not yet construct that charge or its current from
Phi_F.

W3-50 selects and realizes a neutral collective phase-action current for that
construction. Its selection audit excludes signed electromagnetic charge and
localized discrete topology from the positive continuous homogeneous
`eta_F` role, while the displayed canonical action supplies the exact current
and its independent coarse-graining.

## Selected post-W3-42 density closure

### Closure contract

- `CLAIM_ID`: `W3_COSMOLOGY_CONSERVED_RELAXATION_DENSITY_CLOSURE`.
- `CLAIM`: on the selected branch, conservation of `Q_rel=P_F mathcal_V`
  and `mathcal_V/mathcal_V_0=a^3` fixes `P_F/P_F0=a^(-3)` and all exact
  relational consequences below.
- `TYPE`: `AUTHOR_SELECTED_CONSTITUTIVE_POSTULATE_WITH_EXACT_CONSEQUENCES`.
- `MODEL_VERSION`: `W3-COSMOLOGY-v1.0-CONSERVED-RELAXATION-DENSITY`;
  changing the conserved content, density readout, cubic effective-volume
  input, cadence bridge, or branch domain creates a new version.
- `ASSUMPTIONS`: positive normalized scales; an already-connected
  homogeneous-isotropic effective `d=3` branch; one fixed ideal-comoving
  domain; conserved positive `Q_rel`; `P_F=Q_rel/mathcal_V`; and the frozen
  cadence bridge `p^2=P_F/P_F0`.
- `DOMAIN`: regular post-origin intervals after network connection; not the
  Genesis transition, a moving activation boundary, or a local compact-object
  deficit.
- `CONVENTIONS`: `a_0=p_0=A_0=1`; `tau` is process time; `mathcal_V` is
  physical foundation volume of the fixed comoving domain; `P_F` is a
  density-like cadence state and is not silently identified with `Pi_F`.
- `FREEDOM_LEDGER`: the density law has no fitted exponent or free function.
  The conditional operational background completion below adds no exponent or
  free function and registers all of its finite inputs. Numerical background
  parameters, Genesis matching, and all photon--atomic and source-response maps
  remain open.
- `DEPENDENCIES`: the frozen W3-40 causal dictionary, W3-41 mechanical
  nonselection result, and W3-42 effective `d=3` volume branch.
- `METHOD`: exact substitution, logarithmic differentiation, inverse
  substitution, and direct symbolic consistency checks; no data and no
  likelihood.
- `PASS_CONDITION`: every displayed relational identity and inverse has zero
  symbolic residual, the branch preserves the single-driver causal order,
  and no frozen gate is retroactively changed.
- `FAIL_CONDITION`: a nonzero algebraic residual, silent use of
  `P_F=Pi_F`, application across changing activation content, or promotion
  of an uncomputed `a(t)` or observable map.
- `FALSIFIER`: within the declared domain, a derived nonzero source for
  `Q_rel`, failure of `P_F mathcal_V=constant`, or failure of the adopted
  cubic effective-volume law.
- `RESIDUAL`: exact symbolic zero for the density, cadence, operational-scale,
  inversion, `kappa=3`, and `q=-1/3` identities.
- `ERROR_BOUND`: zero algebraic error; numerical and observational error are
  N/A because no numerical approximation or data are used.
- `VALIDITY_HEALTH`: the consequences are exact under the selected postulate;
  conservation of `Q_rel` is selected rather than derived from a foundation
  action. The density closure alone supplies no time evolution; the separate
  conditional operational completion below supplies its leading-EFT equation.
- `BRANCHES`: conserved-density branch selected; W3-41's mechanical
  `P_F=Pi_F` bridge unused; the derived exponent gives `q=-1/3` and `D=0`.
- `OBSERVABLE_MAP`: `A=a/p` is the current ideal relational readout; no
  identification with spectroscopic redshift is made here.
- `FORWARD_MODEL`: N/A until the finite background inputs, photon propagation,
  atomic response, source evolution, and measurement likelihood are supplied.
- `DATA_ROLE`: no data are read or fitted.
- `IDENTIFIABILITY`: the closure removes the W3-40 `A`-only degeneracy via
  `a=A^(2/5)`, `p=A^(-3/5)`, and `P_F/P_F0=A^(-6/5)`.
- `BENCHMARK`: exact recovery of the W3-40 scale identities and the derived
  consequence `q=-1/3`, `D=0`.
- `CLOSURE_FLAGS`: `density_closure_selected=true`,
  `P_F_of_a_fixed=true`, `A_inversion_exact=true`,
  `Q_rel_microdynamics_derived=false`,
  `a_of_t_from_density_closure_alone=false`, and
  `observable_forward_model_derived=false`.
- `CROSSCHECK`: direct exponent algebra and inverse substitution agree;
  `D=0` follows independently from `D=1+3q`.
- `PROVENANCE`: author-selected on 2026-08-22; no external data; frozen
  W3-40/41/42 preregistrations, scripts, results, and checksums.
- `FILES`: this README is canonical; the W3-40, W3-41, and W3-42 READMEs
  carry synchronized downstream-status notes.

For the already-connected, homogeneous-isotropic post-origin branch, RefG now
adopts one physical closure. A fixed ideal-comoving foundation domain carries
an extensive conserved relaxation/coherence content `Q_rel`; the cadence-
controlling scalar `P_F` is its density in the domain's physical foundation
volume:

```text
Q_rel := P_F mathcal_V
dQ_rel/dtau = 0
mathcal_V = mathcal_V_0 a^3
```

With `a_0=1`, this gives the exact, parameter-free relations

```text
P_F/P_F0 = a^(-3)
kappa = -d ln(P_F)/d ln(a) = 3
p = sqrt(P_F/P_F0) = a^(-3/2)
A = a/p = a^(5/2)
```

The exponent `3` is not fitted: it is the volume exponent of the explicitly
selected effective three-dimensional homogeneous-isotropic branch. `Q_rel`
is the conserved content whose density is read as `P_F`; it is not W3-41's
mechanical potential `E_F`. Consequently this closure neither assumes nor
needs `P_F=Pi_F`, where `Pi_F=-dE_F/dV_F`.

This also collapses W3-40's downstream `A`-only equivalence class:

```text
a = A^(2/5)
p = A^(-3/5)
P_F/P_F0 = A^(-6/5)
```

The law applies only after the network is already connected and to a fixed
ideal-comoving content. It does not assert conserved active-domain energy at
the Genesis transition or across a moving activation boundary, where source,
flux, and changing active-cell terms remain necessary. Within its stated
domain, a nonzero source for `Q_rel`, failure of `P_F mathcal_V=constant`, or
failure of the selected cubic effective-volume law falsifies this closure.

W3-46 retains this relation as the selected ideal dilution closure, while the
microscopic conservation ledger now has an exact target. Resonant activity,
localized participation, and the diffuse foundation state must either appear
as internally exchanging components of one conserved content or be derived as
the already-implicit components of `Q_rel`. The algebraic closure above stays
unchanged; its interpretation as the complete microscopic energy-transfer law
is not selected.

The closure fixes `P_F(a)`, `p(a)`, and `A(a)`. By itself it supplies no time
history; the conditional operational completion below provides the expansion
equation. W3-43 below supplies the separate conditional ideal
photon--atomic observable closure.

### Conditional operational geometric completion

#### Dynamics contract

- `CLAIM_ID`: `W3_COSMOLOGY_OPERATIONAL_GEOMETRIC_FLRW_COMPLETION`.
- `CLAIM`: on the leading two-derivative operational EFT branch, one conserved
  nonrelativistic defect sector, one adiabatic radiation sector, the selected
  spatially flat branch, the Einstein--Hilbert `Lambda` term, and the expanding
  sign give a closed first-order background equation for `A`, whose exact
  pullback determines `a`, `p`, and `P_F` histories for finite supplied inputs.
- `TYPE`: `CONDITIONAL_EFFECTIVE_EFT_COMPLETION_WITH_EXACT_PULLBACK`.
- `MODEL_VERSION`: `W3-COSMOLOGY-v1.0-OPERATIONAL-GEOMETRIC-FLRW`; changing the
  effective action, source list, material energy channel, transfer law,
  curvature branch, `Lambda` branch, or scale/time dictionary creates a new
  version.
- `ASSUMPTIONS`: the conditional low-energy Einstein--Hilbert/EFE shell; the
  operational metric with `d tau=p dt` and `A=a/p`; the selected
  `A=a^(5/2)`, `p=a^(-3/2)` closure;
  minimally coupled conserved Noether/proper energy for nonrelativistic
  localized defects; the adiabatic `Q_gamma=0` radiation specialization
  selected here; `k=0`; constant `Lambda`; and the W3-40 expanding branch.
- `DOMAIN`: a connected interval containing `A=1` on the already-connected
  homogeneous-isotropic post-Genesis branch, with `A>0`, `H_A0>0`,
  `Omega_m0>=0`, `Omega_r0>=0`, and `E(A)^2>0` throughout; below the cutoff
  where omitted higher-derivative EFT terms matter; and with no net energy
  transfer between the registered source sectors and the foundation.
- `CONVENTIONS`: `A_0=a_0=p_0=1`; prime is `d/dtau`, dot is `d/dt`;
  `d tau=p dt`; `H_A=(1/A)dA/dtau`; energy density has units of energy per
  operational volume; `[Lambda]=L^(-2)`; and the positive square root is the
  expanding branch.
- `FREEDOM_LEDGER`: there is no fitted function or exponent. The finite
  universal background inputs are `H_A0`, `Omega_m0`, and `Omega_r0`, with
  `Omega_Lambda0=1-Omega_m0-Omega_r0` on `k=0`; an additive time origin is a
  coordinate choice. The numerical inputs, the physical post-Genesis endpoint
  of the EFT interval, and the photon--atomic forward map remain open.
- `DEPENDENCIES`: the selected density closure above, the displayed
  metric/time and `Q_gamma=0` identities, W3-40's expanding causal branch,
  and RefG's conditional low-energy Einstein--Hilbert/EFE architecture.
- `METHOD`: the `00` Einstein equation and an independent lapse variation of
  the same registered effective action, covariant source conservation, exact
  normalization, and substitution of `A=a^(5/2)` and
  `d tau=a^(-3/2)dt`. Both dynamical routes share the declared effective action
  and source map.
- `PASS_CONDITION`: the Hamiltonian constraint, both continuity laws, normalized
  sum rule, scale pullback, and time-coordinate pullback have zero algebraic
  residual; the lapse and `00` routes agree; differentiating the constraint
  with both continuity laws recovers the spatial Einstein equation; both
  implicit solutions differentiate back to their ODEs; and every source and
  freedom is registered.
- `FAIL_CONDITION`: nonconservation on the declared no-transfer branch,
  counting the cadence readout again as a source, using the refractive
  `m_eff` factor as a second energy scaling, a nonzero curvature term, an
  unregistered source, or a nonzero exact residual.
- `FALSIFIER`: a derived RefG source map in which the conserved operational
  gravitational energy is not the Noether/proper channel, a required nonzero
  transfer law, or unsuppressed higher-derivative terms in the stated domain
  falsifies this branch.
- `RESIDUAL`: exact symbolic zero for the lapse/`00` constraint agreement,
  both continuity laws, Hamiltonian normalization, `Omega` sum rule, spatial
  Einstein consistency equation, `A`-to-`a` pullback, `tau`-to-`t` pullback,
  and both implicit-history derivatives; exact key-set equality for the finite
  source registry and freedom ledger.
- `ERROR_BOUND`: zero algebraic error inside the displayed truncated model;
  the EFT truncation error is `OPEN` until a microscopic cutoff and
  higher-order coefficients are supplied.
- `VALIDITY_HEALTH`: the registered Einstein--Hilbert dust--radiation system
  is covariantly conserved and uses one geometric readout of foundation
  relaxation. The foundation action and the microscopic value of `Lambda`
  remain underived.
- `BRANCHES`: flat, expanding, leading-EH, no-transfer branch selected;
  `Q_rel` and `P_F` occupy the cadence/geometry dictionary, while localized
  Noether/proper energy and radiation occupy the operational source tensor.
- `OBSERVABLE_MAP`: `A` is the ideal operational scale. Its identification
  with spectroscopic redshift or a measured Hubble history remains open.
- `FORWARD_MODEL`: N/A until the photon, atomic, source, selection, and
  likelihood maps are supplied.
- `DATA_ROLE`: no data are read or fitted; the finite inputs are uncalibrated.
- `IDENTIFIABILITY`: supplied finite inputs fix the background ODE on each
  connected interval with `E(A)^2>0`; an additive time origin fixes its
  coordinate placement. This stage does not infer the inputs from observations.
- `BENCHMARK`: standard flat dust--radiation--`Lambda` FLRW evolution in `A`,
  followed by the exact RefG scale and time pullbacks.
- `CLOSURE_FLAGS`: required `true` are
  `operational_constraint_selected`, `operational_source_map_selected`,
  `finite_source_registry_complete`, `finite_freedom_ledger_complete`,
  `lapse_00_constraint_agreement_exact`, `matter_continuity_exact`,
  `radiation_continuity_exact`, `Hamiltonian_constraint_normalization_exact`,
  `Omega_sum_rule_exact`, `spatial_Einstein_consistency_exact`,
  `scale_pullback_exact`, `time_coordinate_pullback_exact`,
  `implicit_history_derivatives_exact`,
  `a_of_tau_equation_derived_within_conditional_EFT`, and
  `a_of_t_equation_derived_within_conditional_EFT`; required `false` are
  `operational_source_map_microphysically_derived`,
  `foundation_hamiltonian_derived`, `EFT_truncation_controlled`,
  `Lambda_value_derived`, `Genesis_matching_derived`,
  `numerical_history_fixed`, and `observable_forward_model_derived`.
  `conditional_background_pass` is the logical `AND` of every required-true
  flag and the negation of every required-false flag.
- `CROSSCHECK`: derive the Hamiltonian constraint from the `00` EFE and from
  lapse variation of the reduced action; recover both source powers from their
  continuity laws; compare the direct spatial EFE with the result of
  differentiating the constraint; verify both RefG pullbacks and both implicit
  histories by direct differentiation.
- `DECISION_STATUS`: `PASS_CONDITIONAL_BACKGROUND_EQUATION__MICROPHYSICS_PARAMETERS_AND_OBSERVABLES_OPEN`.
- `PROVENANCE`: registered on 2026-08-22 following the author's geometric RefG
  clarification and the retained conditional EFT architecture; the versioned
  exact verifier `w3_cosmology_operational_geometric_flrw.py` passes with
  Python 3.10.6 and SymPy 1.13.3; its source SHA-256 is
  `57c5542b0959734e820fd911dfe463504432d1aa568467deb719b786ae87b055`.
  It reads no external data, fits nothing, writes no files, and emits its
  deterministic JSON report to standard output; the W3-40/41/42 inputs are
  frozen by their own contracts.
- `FILES`: this README records the completion; the
  [exact symbolic verifier](w3_cosmology_operational_geometric_flrw.py)
  reproduces its registered residuals and closure flags; `RefG_Formal_Proof.md`
  and the displayed self-contained dictionary provide its upstream EFT and
  metric inputs.

Let a prime denote `d/dtau` and define
`H_a^(tau)=a'/a`. The selected density closure gives

```text
P_F' + 3 H_a^(tau) P_F = 0
H_A^(tau) = (1/A) dA/dtau = (5/2) H_a^(tau)
```

These are conservation and scale identities. They hold for every positive
differentiable history `a(tau)` and therefore do not determine expansion.

The strongest existing dynamical shell is RefG's
[conditional low-energy Einstein--Hilbert/EFE architecture](../Lagrangian_Formulation/RefG_Formal_Proof.md),
combined with the self-contained operational metric/time dictionary displayed
above.
For a homogeneous isotropic operational FLRW completion it gives

```text
[H_A^(tau)]^2 =
    (8 pi G/(3 c0^2)) epsilon_eff(A)
    + Lambda c0^2/3
    - k c0^2/A^2
```

Here `epsilon_eff` is operational effective energy density. Because `A` is
dimensionless, `[k]=L^(-2)`; `k>0` denotes positive operational spatial
curvature and contributes with the displayed minus sign. Likewise,
`[Lambda]=L^(-2)`, and `Lambda>0` raises `[H_A^(tau)]^2`. The metric/time
dictionary does not select global spatial curvature; `k=0` is the separate
effective branch selected in the completion below.
Substituting `A=a^(5/2)` gives the exact foundation-scale interface

```text
(25/4) (a'/a)^2 =
    (8 pi G/(3 c0^2)) epsilon_eff(a^(5/2))
    + Lambda c0^2/3
    - k c0^2/a^5
```

Since `d tau=p dt=a^(-3/2)dt`, the same constraint in coordinate time is

```text
(25/4) a (da/dt)^2 =
    (8 pi G/(3 c0^2)) epsilon_eff(a^(5/2))
    + Lambda c0^2/3
    - k c0^2/a^5
```

RefG's refractive field is the operational geometry. The minimum completion
uses one metric action, with foundation relaxation appearing once through the
metric dictionary:

```text
S_op = [c0^3/(16 pi G)] int d^4x sqrt(-g) (R-2 Lambda)
       + S_m[g,psi_m] + S_r[g,psi_r] + S_boundary

G_mn + Lambda g_mn = (8 pi G/c0^4) (T_mn^m + T_mn^r)
```

Here `x^0=c0 tau`, and `S_boundary` is the standard Gibbons--Hawking--York
fixed-boundary term. The material tensor uses the conserved Noether/proper
energy of localized nonrelativistic defects, the same invariant energy channel
that supplies inertial and gravitational charge. The factor `m_eff/m_0=p` is
its external refractive readout and is already represented by the metric
dictionary. `Q_rel` and `P_F` complete their role through `p(a)` and `A(a)`.
The operational source tensor in this model version consists exactly of the
registered localized-defect and radiation sectors.

The independent homogeneous variation keeps the lapse until after variation:

```text
ds_op^2 = N(lambda)^2 c0^2 d lambda^2 - A(lambda)^2 d chi^2

S_red/V_c = int d lambda {
    - [3 c0^2/(8 pi G)] [A/N] (dA/dlambda)^2
    - N A^3 [epsilon_m + epsilon_r + Lambda c0^4/(8 pi G)]
}
```

The source term is the reduced matter Hamiltonian form. Varying `N`, then
setting `N=1` and `lambda=tau`, gives exactly the displayed flat `00`
Hamiltonian constraint.

On the registered no-transfer branch,

```text
P_m = 0
P_r = epsilon_r/3
epsilon_m' + 3 H_A^(tau) epsilon_m = 0
epsilon_r' + 4 H_A^(tau) epsilon_r = 0

epsilon_m = epsilon_m0 A^(-3)
epsilon_r = epsilon_r0 A^(-4)
```

The completion selects the spatially flat branch `k=0`. Define

```text
Omega_m0      = 8 pi G epsilon_m0/(3 c0^2 H_A0^2)
Omega_r0      = 8 pi G epsilon_r0/(3 c0^2 H_A0^2)
Omega_Lambda0 = Lambda c0^2/(3 H_A0^2)

E(A)^2 = Omega_r0 A^(-4) + Omega_m0 A^(-3) + Omega_Lambda0
Omega_r0 + Omega_m0 + Omega_Lambda0 = 1
H_A^(tau) = +H_A0 E(A)
```

The corresponding spatial Einstein equation is

```text
A''/A = -(H_A0^2/2) [
    Omega_m0 A^(-3)
    + 2 Omega_r0 A^(-4)
    - 2 Omega_Lambda0
]
```

Direct evaluation of the spatial EFE gives this equation; differentiating the
Hamiltonian constraint and using both continuity laws reproduces it. The source
sectors determine the rate of the single operational geometric scale `A`,
hence the rate of `a`; W3-40's causal chain `a -> P_F -> p` retains one
material response and one operational readout. Pulling the constraint back
through `A=a^(5/2)` gives

```text
(25/4) (a'/a)^2 = H_A0^2 [
    Omega_r0 a^(-10)
    + Omega_m0 a^(-15/2)
    + Omega_Lambda0
]

(25/4) a (da/dt)^2 = H_A0^2 [
    Omega_r0 a^(-10)
    + Omega_m0 a^(-15/2)
    + Omega_Lambda0
]
```

Equivalently, the two first-order histories are

```text
da/dtau = (2/5) H_A0 a E(a^(5/2))
da/dt   = (2/5) H_A0 a^(-1/2) E(a^(5/2))
```

Anchoring the integration at the normalized present point `A_0=1`, the unique
implicit expanding solutions on each connected interval with `E(A)^2>0` are

```text
tau-tau_0 = H_A0^(-1) int_[1]^A du/[u E(u)]
t-t_0     = H_A0^(-1) int_[1]^A u^(-2/5) du/E(u)
```

Thus the functional freedom in `a(t)` is closed on this conditional EFT
branch. A numerical history requires only the registered finite inputs and the
choice of time origin. The physical endpoint at which this post-Genesis EFT
attaches to the Genesis transition remains a separate open interface. `H_A0`
is the process-time expansion rate at `A=1`. W3-43 proves
`H_kin,0=H_A0` on its selected ideal atomic branch, but identification with a
specific measured Hubble estimator still belongs to the open astrophysical
clock, calibration, and data forward model. On the present leading-EH branch,
positive `Lambda` carries late-time operational acceleration. A future
`Lambda`-free RefG acceleration law would be a different geometric action and
therefore a new model version.

The metric/process dictionary is checked directly in W3-43. W3-40 supplies
the active single-driver interpretation: foundation expansion is primary,
while pressure relaxation and material contraction are dependent stages of
that one trajectory.

## W3-43 conditional ideal photon--atomic bridge

W3-43 starts from the already-selected operational metric and background; it
does not add a second expansion or a second material-scale effect. The common
foundation cadence `p` cancels from the dimensionless photon/atom endpoint
ratio. The eikonal and affine-geodesic routes independently give

```text
omega_o/omega_e = A_e/A_o
```

and neighboring null fronts give

```text
Delta tau_o/Delta tau_e = A_o/A_e.
```

For the selected universal local atomic standard this closes

```text
1+z = A_o/A_e
H_kin = H_A.
```

With `A_o=1` and the conditional flat dust--radiation--`Lambda` background,

```text
E_z(z)^2 = Omega_r0 (1+z)^4 + Omega_m0 (1+z)^3
           + 1-Omega_m0-Omega_r0
chi(z) = (c0/H_A0) integral_0^z du/E_z(u)
D_A(z) = chi(z)/(1+z)
D_L(z) = (1+z) chi(z) = (1+z)^2 D_A(z).
```

`D_A` follows from the emission-end transverse metric. The observer-sphere
area, photon-energy loss, and arrival-rate loss determine the bolometric flux;
solving the positive luminosity-distance definition then reproduces the same
`D_L` as Etherington reciprocity. Thus the distance law is derived from
independent endpoint geometry and flux bookkeeping, not inserted as a target.

The wider atomic and chronometer boundary remains explicit:

```text
nu_A(A) = nu_A0/g(A),  g(1)=1
1+z_spec = (A_o/A_e) g(A_e)/g(A_o)
H_CC = H_A [1-d ln g/d ln A]/C(A)
C(A) = d tau_SPS/d tau > 0.
```

The selected ideal branch is `g=1`. Neither `g(A)` nor the
stellar-population clock response `C(A)` has been derived or calibrated, so
`H_A0` is not identified here with any specific measured `H_0` estimator.
Likewise, intrinsic supernova luminosity, light-curve and population
evolution, dust and hosts, K-corrections, selection, calibration, covariance,
likelihood, and numerical parameter inference remain open.

The exact verifier reads no observational data, writes no files, inherits
only `H_A0`, `Omega_m0`, and `Omega_r0`, detects all seven registered negative
mutations, and returns
`PASS_CONDITIONAL_IDEAL_OBSERVABLE_MAP__ASTROPHYSICAL_FORWARD_MODEL_AND_DATA_TEST_OPEN`.
This is exact conditional equivalence to the corresponding flat
dust--radiation--`Lambda` FLRW ideal observables for the same inputs; it is
neither an observational pass nor evidence of empirical preference.

The frozen contract is
[W3-43 preregistration](Photon_Atomic_Observable_Bridge/w3_43_photon_atomic_observable_bridge_preregistration.md);
the
[exact verifier](Photon_Atomic_Observable_Bridge/w3_43_photon_atomic_observable_bridge.py)
reproduces the residual, registry, dependency, schema, and mutation checks.

One exact thermal result is already decisive for future work. On the
adiabatic radiation branch, Q_gamma=0 gives T A=constant; with the
conditional map 1+z=A0/Ae, this is the standard T_e=T_today(1+z) law.
Faster cadence alone cannot produce a lower temperature. A different
temperature requires a derived source history, equation of state, or
non-universal sector response.

## W3-44 bounded numerical ideal-observable degeneracy

W3-44 independently implements the RefG route in `A` with adaptive
quadrature and the matched flat dust--radiation--`Lambda` route in `z` with
composite Simpson integration. The registry freezes two input dictionaries
and thirteen redshifts from `1e-4` through `3`. Recovered redshift,
signal-arrival dilation, `H`, `chi`, `D_A`, `D_L`, and `mu` agree at every
registered point. The largest absolute `D_L` difference is approximately
`7.1e-11 Mpc`, and the largest error-bound ratio is approximately `1.21e-4`
against a pass threshold of `1`.

The verifier also passes its half-resolution convergence check, pins every
upstream dependency, and detects all six frozen negative mutations. Its exact
supernova check is derived from

```text
D_L = (c0/H_0) d(z;Omega)
mu = 5 log10[D_L/Mpc] + 25
m_B^model = M_B + mu.
```

Consequently, `H_0 -> lambda H_0` together with
`M_B -> M_B+5 log10(lambda)` leaves the predicted supernova magnitude
unchanged. Supernova magnitudes alone therefore cannot identify absolute
`H_0` without an external absolute calibration. A catalogue fit using the
same ideal prediction vector, nuisance treatment, and covariance would give
the same likelihood to both descriptions and could not select between their
ontologies.

The verifier returns
`PASS_BOUNDED_NUMERICAL_IDEAL_OBSERVABLE_DEGENERACY__NO_DATA_FIT_OR_EMPIRICAL_PREFERENCE`.
This closes only the bounded numerical implementation and identifiability
regression. No observational catalogue is read, no fit is performed, and no
observational pass or empirical preference is claimed.

The frozen contract is
[W3-44 preregistration](RefG_Flat_LCDM_Ideal_Observable_Degeneracy/w3_44_refg_flat_lcdm_ideal_observable_degeneracy_preregistration.md);
the
[numerical verifier](RefG_Flat_LCDM_Ideal_Observable_Degeneracy/w3_44_refg_flat_lcdm_ideal_observable_degeneracy.py)
reproduces the dependency, two-route, convergence, exact-identity, mutation,
and schema checks.

## W3-45 active-phase interface to the existing Einstein--Hilbert Lambda

Here *active phase* means the homogeneous manifested post-Genesis vacuum in
an already-connected operational interior. It is not the pre-geometric
foundation. W3-39's `U` is likewise a post-origin bookkeeping phase. Its
baseline is absorbed into `Lambda_bare`, and the matched phase offset is

```text
epsilon_star = epsilon_A - epsilon_U = -L.
```

Conditional on this offset being stationary and extensive in operational
volume,

```text
E_star = epsilon_star V_op
P_star = -dE_star/dV_op = -epsilon_star
w_star = -1
Lambda_phase = 8 pi G epsilon_star/c0^4.
```

It therefore enters the already-selected action only through

```text
Lambda_eff = Lambda_bare + Lambda_phase.
```

This is one representation of one Einstein--Hilbert term. Writing both
`epsilon_star` as an independent source and `Lambda_phase` again in the
geometric term would double-count the same contribution. The reduced-action
identity and the Friedmann-source identity both verify this equivalence
exactly.

Extensivity is essential. A fixed total energy in an expanding comoving cell
has `epsilon=C/V_op`, `P=0`, and `w=0`, so it is matter-like and cannot be
promoted to `Lambda`. More generally, `E proportional to V_op^n` gives
`w=-n`; a stationary energy density uniquely selects the extensive `n=1`
branch.

The vacuum pressure `P_star` is distinct from the cadence scalar `P_F`, the
mechanical generalized pressure `Pi_F`, and the thermal pressure `P_th`.
Nothing in this gate identifies them. `Q_rel` and `P_F` retain only their
geometry--cadence roles. With the frozen W3-39 sign convention, a positive
`Lambda_phase` corresponds to `L<0`, the input-requiring activation branch.

Only `Lambda_eff` is identifiable in the current effective action:

```text
epsilon_star -> epsilon_star + delta_epsilon
Lambda_bare -> Lambda_bare - 8 pi G delta_epsilon/c0^4
```

leaves `Lambda_eff` unchanged. The absolute phase-energy normalization,
`epsilon_star` itself, `Lambda_bare=0`, the phase potential, the
foundation-to-operational matching, the Genesis energy source, and radiative
stability therefore remain open. No data are read or fitted, and no
observational claim follows from this exact interface.

The verifier returns
`PASS_EXACT_CONDITIONAL_ACTIVE_PHASE_LAMBDA_INTERFACE__ABSOLUTE_ENERGY_NORMALIZATION_AND_LAMBDA_VALUE_OPEN`
and detects all eight registered negative mutations. The frozen contract is
[W3-45 preregistration](Active_Phase_Lambda_Interface/w3_45_active_phase_lambda_interface_preregistration.md);
the
[exact symbolic verifier](Active_Phase_Lambda_Interface/w3_45_active_phase_lambda_interface.py)
reproduces its dependency, residual, registry, schema, and mutation checks
without writing files.

### Single-foundation-state interpretation and stopping boundary

The intended RefG ontology contains one foundation state. If produced,
`epsilon_star` is its homogeneous stationary energy readout, `P_star` is
the volume response of that same energy, and `Lambda_phase` is the geometric
rewriting of the same coefficient. These are three roles of one contribution,
not three sources. The action records the contribution once, either as the
constant state term or inside `Lambda_eff`.

`P_F`, `Pi_F`, and the operational metric likewise have different defined
roles without becoming independent substances. `P_F` controls the
scale-and-cadence dictionary, `Pi_F` is the mechanical volume derivative, and
the metric is the refractive geometric readout. The current files derive
neither `P_F=Pi_F` nor a map between `P_F` and `epsilon_star`. Distinguishing
these symbols prevents an unsupported equality; it does not assert multiple
underlying media or independent physical sources.

Lower foundation pressure corresponds to stronger refractive gravity on the
selected branch. This stage introduces no strict `1/P_F` law: the exact
constitutive map has not yet been derived. A stationary homogeneous offset,
if derived, can be represented once through W3-45's `Lambda_phase`; the
evolving local/global relaxation state is not itself `Lambda`.

W3-46 now selects the minimum post-Genesis compressional meaning: `eta_F`
tracks distinguishable coherent participation and `J_R` tracks the resonant
phase/current needed to distinguish a stationary trace from radiation. This
selection supplies the physical core of the relaxation feedback. The complete
pregeometric configuration and symmetry remain the missing input for a master
action: they must generate the first relations, their transformation law, and
the later phase, shear, orientation, topology, adjacency, and measure. The
Einstein--Hilbert action remains the connected post-Genesis low-energy
endpoint.

W3-47 now supplies the bounded state-evolution, pressure, and locked-coupling
kernel. It finds no positive homogeneous fixed point: on the expanding branch
`eta_F` decreases toward the asymptotic boundary `eta_F=0`. Its declared
foundation bins prove only exact cancellation of antisymmetric internal
transfers, not a microscopic foundation-energy law or a complete sector
decomposition. Additional background algebra cannot determine
`epsilon_star`, `Lambda_bare`, or `Lambda_eff`.

## W3-46 active-participation and resonance-feedback closure

W3-46 has status
`AUTHOR_SELECTED_PARTICIPATION_RELAXATION_FEEDBACK_CLOSURE__QUANTITATIVE_DYNAMICS_AND_ENERGY_TRANSFER_OPEN`.
It closes the post-Genesis variable meaning, the one-state local/global
interpretation, the stationary/radiative distinction, and the negative
feedback direction. It preserves the W3-40--45 exact identities within their
registered conditional domains and adds no new observable factor, fit
parameter, source, or `Lambda` contribution.

The full contract is the
[W3-46 active-participation and resonance-feedback record](Active_Participation_Resonance_Feedback/w3_46_active_participation_resonance_feedback_contract.md).
No script or result artifact accompanies this qualitative architecture
selection.

## W3-47 post-Genesis participation kernel

W3-47 has status
`PASS_EXACT_CONDITIONAL_PARTICIPATION_BACKGROUND_MATCHING__NO_POSITIVE_FIXED_POINT__MICROSCOPIC_ENERGY_TRANSFER_OPEN`.
It fixes the conditional homogeneous dictionary and exact pullback

```text
P_F/P_F0=eta_F,  p=c_lock=eta_F^(1/2),
a=eta_F^(-1/3),  A=eta_F^(-5/6),
eta_F'=-(6/5) H_A eta_F.
```

The flatness slot is enforced as
`Omega_Lambda0=1-Omega_m0-Omega_r0`; the late boundary powers are derived
from this production equation. The positive-`Lambda` branch is one-sided
exponentially attracting, while the pure matter and radiation limits are
one-sided nonhyperbolic and asymptotic. There is no positive interior fixed
point.

The foundation-side registry `E_total=E_L+E_N+E_R` is not added to the
operational stress tensor. Its antisymmetric sources cancel internally, but
W3-47 derives no maps from these bins to operational matter, radiation, or
the already-counted `Lambda_eff` slot. The stationary zero-flux rule applies
only to the cycle-averaged radiative boundary flux.

The full frozen contract is the
[W3-47 preregistration](Active_Participation_Resonance_Feedback/w3_47_post_genesis_evolution_pressure_coupling_kernel_preregistration.md);
the
[W3-47 no-write symbolic verifier](Active_Participation_Resonance_Feedback/w3_47_post_genesis_evolution_pressure_coupling_kernel.py)
checks its dependencies, flatness, exact identities, fixed-point class,
conditional registry, schemas, and same-validator mutations.

The exact stopping boundary is now local and physical: the microscopic
continuity/current law, sector definitions and normalizations, transfer
rates, resonance transport, foundation action, and numerical `Lambda` remain
open.

## W3-48 local coherence-current bridge

W3-48 has main status
OPEN_MICRO_TO_W3_47_BRIDGE__LOCAL_COHERENT_PARTICIPATION_CURRENT_UNDERIVED
and subsidiary status
PASS_EXACT_CONDITIONAL_COHERENCE_BALANCE_TO_W3_47_EQUIVALENCE.

The conditional local L/N/R energy balances cancel all antisymmetric
internal transfers. The diagnostic identification Q_C/Q_C0=eta_F a^3 and
the assumed integrated moving-cell balance give

    eta_F'/eta_F = -3 H_a + Gamma_C.

Combining this balance with the frozen maps p^2=eta_F and A=a/p gives

    eta_F'/eta_F = -(6/5) H_A + (2/5) Gamma_C,
    R_eta = (2/5) Gamma_C.

The target W3-47 law is therefore exactly equivalent to Gamma_C=0. Nonzero
production and outward-leakage controls both produce the registered nonzero
residual with the correct sign. The selected L/N/R internal-transfer symbols
do not enter this candidate balance, so that ledger supplies no equation for
Gamma_C.

The dependency audit finds one immediate missing physical input: a foundation
rule must construct the local density n_C[Phi_F], the flux j_C[Phi_F], and
their coarse-graining map to eta_F. The resulting dynamics and boundary
conditions must then determine Gamma_C. They derive W3-47 precisely when
that result is Gamma_C=0.

The full record is the
[W3-48 preregistration](Active_Participation_Resonance_Feedback/w3_48_local_coherence_current_bridge_preregistration.md);
the
[W3-48 no-write symbolic verifier](Active_Participation_Resonance_Feedback/w3_48_local_coherence_current_bridge.py)
checks the exact rate bridge, dependency hashes, source and leakage controls,
and the absence of the selected energy-transfer symbols from the candidate
rate equation.

This is the physical stopping boundary. No oscillon profile family, particle
mass, size, stability, spectrum, full PDE, or automatic successor stage is
opened.

## W3-50 neutral collective phase-density bridge

W3-50 has status
PASS_EXACT_CONDITIONAL_NEUTRAL_PHASE_DENSITY_CANDIDATE_CURRENT__W3_48_BRIDGE_CLOSED_GIVEN_SELECTED_ETA_AND_CUBIC_MEASURE__MASTER_FOUNDATION_ORIGIN_OPEN.

The author-selected state meaning now identifies `eta_F` with the normalized
density of organized neutral collective phase action. Its integral `Q_C` is
the extensive quantity. Phase-locking quality, `c_lock`, `I_R`, and `J_R`
remain distinct state readouts.

W3-50 selects the minimum candidate dynamics

    Psi_C=sqrt(n_C) exp(i theta_C),
    S_C=integral d tau d mu_a
        [n_C partial_tau theta_C-H_C(n_C,D_i theta_C,X_slow)].

The internal phase is distinct from process time and electromagnetic phase.
Phase-difference-only interactions preserve one exact common shift. Variation
of that phase gives an exact positive phase-action current. In the selected
comoving chart, a differentiable isotropic Hamiltonian and
`D_i theta_C=0` give zero relative current on the homogeneous branch.

The conditionally selected W3-42 three-dimensional uniform-dilation measure
then gives

    Q_C/Q_C0=eta_F a^3=1,
    Gamma_C=0,
    R_eta=(2/5)Gamma_C=0.

With the W3-47 pressure and operational maps, the same result yields
`eta_F'/eta_F=-(6/5)H_A`. Along W3-46's feedback direction, increasing
`I_R` moves the state toward larger `a` and lower `eta_F`: the total
organized phase action is conserved while its density is diluted over the
enlarged measure. Pressure relaxation and material rescaling are internal
readings of this single redistribution.

This model version resolves the previously open eta-current identification
with an explicit author-selected constitutive meaning. The internal phase, exact
symmetry, and canonical action are W3-50 candidate dynamics. Their
pregeometric origin, the physical selection of the cubic measure, the full
Hamiltonian and its stress response, and `J_R` transport remain open.

The full decision is the
[W3-50 neutral collective phase-density bridge contract](Active_Participation_Resonance_Feedback/w3_50_neutral_collective_phase_density_bridge_contract.md).
The existing W3-48 verifier supplies the required rate-algebra regression;
no additional script is needed for this variational construction.

## W3-55 relational invariants and relative-scale reconstruction

W3-55 has status
`PASS_EXACT_CONDITIONAL_INVARIANT_SEPARATION_AND_RELATIVE_SCALE_RECONSTRUCTION__COUNT_CHARGE_IDENTIFICATION_ABSOLUTE_SCALE_AND_COFRAME_MEASURE_MATCHING_OPEN`.

The audit keeps two exact records physically separate. W3-40's `N_12` is the
fixed path inventory under its single relational-step/link counting
convention for a selected ideal-comoving pair; the intuitive
particles-and-bonds description is not a second count added to it.
W3-50/W3-54's `Q_C` is the independently conserved neutral Noether phase charge, with
`Q_C/Q_C0=eta_F a^3=1` on the selected homogeneous branch. No current result
identifies `N_12` with `Q_C` or with a universal vertex inventory.

Combining the registered density law with `P_F/P_F0=eta_F`, `p^2=eta_F` and
`A=a/p` gives the exact positive-branch inverse map

    a=A^(2/5),
    p=A^(-3/5),
    eta_F=P_F/P_F0=A^(-6/5).

This is a universal normalized relative-scale reconstruction, not an
absolute dimensional ruler. The reference step length `ell_F0` remains
unidentified, no second cosmological factor is introduced, and the active
meanings of `n_C`, `eta_F` and the W3-54 Hilbert source are unchanged.

The fixed path is already post-Genesis and registered relative to the
existing `R_act` evolution; it is not a Genesis-front or global vertex count.
The full decision and symbolic/provenance audit are in the
[W3-55 relational invariant separation contract](../Relational_Invariant_Separation_and_Relative_Scale/w3_55_relational_invariant_separation_relative_scale_contract.md).
This bounded audit closes here; a microscopic node-to-current or
node-to-coframe theorem is not assumed.
