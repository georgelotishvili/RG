#!/usr/bin/env python3
"""Real CC + radial BAO conditional clock fit (IJMPD R5 frozen protocol).

Default is read-only and offline. --write-artifacts writes only
relative_clock_observations.json and fig4_relative_clock_test.pdf.
No old generator, ledger, or figures 1--3 are changed. Inputs retain original
SDSS text and hashes. This is a fit to published compressed data, conditional on
the stated smooth reconstruction and diagonal CC errors, not full-systematic
validation of a gravity or stellar-evolution model.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import platform

import numpy as np
import scipy
from scipy.linalg import block_diag, solve_triangular
from scipy.optimize import brentq, least_squares


OPERATION_ID = "IJMPD_R5_OBSERVATIONAL_RELATIVE_CLOCK"
DELTA_95 = 3.841459


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_inputs(path: Path) -> tuple[dict, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    data = json.loads(path.read_text(encoding="utf-8"))
    cc = data["cc"]["rows"]
    return (data, np.array([r["z"] for r in cc]),
            np.array([r["H"] for r in cc]), np.diag([r["sigma"]**2 for r in cc]),
            np.array(data["bao"]["z"]), np.array(data["bao"]["B"]))


class JointClock:
    """Positive logH reconstruction with likelihood in the original variables."""

    def __init__(self, zc, hc, ccov, zb, bao, bcov, degree):
        self.degree = degree
        self.zc, self.hc, self.zb, self.bao = map(np.asarray, (zc, hc, zb, bao))
        self.ccov, self.bcov = np.asarray(ccov), np.asarray(bcov)
        self.xc, self.xb = np.log1p(self.zc), np.log1p(self.zb)
        self.npar = degree + 3
        self.dc = np.zeros((len(zc), self.npar))
        self.db = np.zeros((len(zb), self.npar))
        self.dc[:, 0] = 1
        for j in range(1, degree + 1):
            self.dc[:, j] = self.xc**j
            self.db[:, j] = -self.xb**j
        self.db[:, -2] = 1
        self.db[:, -1] = -self.xb
        self.design = np.vstack((self.dc, self.db))
        self.y = np.r_[hc, bao]
        self.cov = block_diag(ccov, bcov)
        self.chol = np.linalg.cholesky(self.cov)

    def predict(self, theta):
        return np.exp(self.design @ theta)

    def residual(self, theta):
        return solve_triangular(self.chol, self.predict(theta) - self.y, lower=True)

    def jacobian(self, theta):
        return solve_triangular(self.chol, self.predict(theta)[:, None] * self.design, lower=True)

    def initial(self, kappa=0.):
        # This logarithmic regression initializes the optimizer only. The actual
        # likelihood and every profile evaluation use the original data units.
        a = np.polynomial.polynomial.polyfit(self.xc, np.log(self.hc), self.degree,
                                            w=self.hc / np.sqrt(np.diag(self.ccov)))
        shape = sum(a[j] * self.xb**j for j in range(1, self.degree + 1))
        b = np.mean(np.log(self.bao) + shape + kappa * self.xb)
        return np.r_[a, b, kappa]

    def fit(self, start=None, fixed_kappa=None, bounds_kappa=(-3., 3.)):
        start = self.initial() if start is None else np.asarray(start).copy()
        if fixed_kappa is None:
            lower, upper = np.full(self.npar, -np.inf), np.full(self.npar, np.inf)
            lower[-1], upper[-1] = bounds_kappa
            start[-1] = np.clip(start[-1], lower[-1] + 1e-8, upper[-1] - 1e-8)
            result = least_squares(self.residual, start, jac=self.jacobian,
                                   bounds=(lower, upper), x_scale="jac",
                                   xtol=2e-13, ftol=2e-13, gtol=2e-13, max_nfev=2500)
            theta = result.x
        else:
            def unpack(v):
                return np.r_[v, fixed_kappa]
            result = least_squares(lambda v: self.residual(unpack(v)), start[:-1],
                                   jac=lambda v: self.jacobian(unpack(v))[:, :-1],
                                   x_scale="jac", xtol=2e-13, ftol=2e-13,
                                   gtol=2e-13, max_nfev=2500)
            theta = unpack(result.x)
        if not result.success or not np.all(np.isfinite(theta)):
            raise RuntimeError(f"Likelihood minimization failed: {result.message}")
        residual = self.residual(theta)
        return {"theta": theta, "chi2": float(residual @ residual),
                "residual": residual, "optimality": float(result.optimality),
                "evaluations": result.nfev}

    def profile(self):
        bounds = (-3., 3.)
        best = min((self.fit(self.initial(k), bounds_kappa=bounds) for k in (-1., 0., 1.)),
                   key=lambda row: row["chi2"])
        cache = {}

        def prof(k):
            k = float(k)
            if k not in cache:
                cache[k] = self.fit(best["theta"], fixed_kappa=k)
            return cache[k]["chi2"]

        # Widen only when the minimum or the 95% interval reaches the initial
        # bracket. The bracket is numerical, never a prior on kappa.
        expansions = 0
        while (min(best["theta"][-1]-bounds[0], bounds[1]-best["theta"][-1]) < 1e-5
               or min(prof(bounds[0]), prof(bounds[1])) < best["chi2"] + DELTA_95):
            expansions += 1
            if expansions > 5:
                raise RuntimeError("Profile interval remains open after bracket expansion")
            bounds = (2*bounds[0], 2*bounds[1])
            best = self.fit(best["theta"], bounds_kappa=bounds)
            cache.clear()
        grid = np.unique(np.r_[np.linspace(*bounds, 121), best["theta"][-1]])
        curve = np.array([prof(k) for k in grid]) - best["chi2"]
        if curve.min() < -1e-7:
            raise RuntimeError("Profile found a lower minimum than the joint fit")
        intervals = {}
        for label, delta in (("68", 1.), ("95", DELTA_95)):
            roots = []
            f = curve - delta
            for a, b, fa, fb in zip(grid[:-1], grid[1:], f[:-1], f[1:]):
                if fa * fb < 0:
                    roots.append(brentq(lambda k: prof(k)-best["chi2"]-delta,
                                        a, b, xtol=2e-11))
            if len(roots) != 2:
                raise RuntimeError(f"Expected one bounded {label}% profile interval, got {roots}")
            intervals[label] = roots
        theta = best["theta"]
        jac = self.jacobian(theta)
        cov_local = np.linalg.inv(jac.T @ jac)
        points = self.predict(theta)
        return {"degree": self.degree, "role": "primary" if self.degree == 2 else "sensitivity",
                "kappa": float(theta[-1]), "beta_q2": float(5*theta[-1]/3),
                "kappa_profile_68": intervals["68"], "kappa_profile_95": intervals["95"],
                "beta_q2_profile_68": (5*np.array(intervals["68"])/3).tolist(),
                "beta_q2_profile_95": (5*np.array(intervals["95"])/3).tolist(),
                "chi2": best["chi2"], "nominal_dof": len(self.y)-self.npar,
                "chi2_cc": float(best["residual"][:len(self.hc)] @ best["residual"][:len(self.hc)]),
                "chi2_bao": float(best["residual"][len(self.hc):] @ best["residual"][len(self.hc):]),
                "delta_chi2_kappa_zero": prof(0.)-best["chi2"],
                "parameters": theta.tolist(), "parameter_order": ["a0"]+[f"a{j}" for j in range(1,self.degree+1)]+["b","kappa"],
                "local_covariance_for_display": cov_local.tolist(),
                "prediction_cc": points[:len(self.hc)].tolist(),
                "prediction_bao": points[len(self.hc):].tolist(),
                "profile_grid_kappa": grid.tolist(), "profile_grid_delta_chi2": curve.tolist(),
                "profile_bracket": list(bounds), "bracket_expansions": expansions,
                "optimizer_optimality": best["optimality"]}


def verify_sources(data):
    sources = {r["filename"]: r for r in data["bao"]["raw_sources"]}
    for row in sources.values():
        assert hashlib.sha256(row["raw_utf8"].encode("utf-8")).hexdigest() == row["sha256"]
    z, mean, blocks = [], [], []
    for sample in ("DR12_LRG", "DR16_LRG", "DR16_QSO"):
        prefix = f"sdss_{sample}_BAO_DMDH"
        raw = sources[prefix+".txt"]["raw_utf8"]
        rows = [r.split() for r in raw.splitlines() if r.strip()]
        keep = [i for i,r in enumerate(rows) if r[2] == "DH_over_rs"]
        z.extend(float(rows[i][0]) for i in keep)
        mean.extend(float(rows[i][1]) for i in keep)
        cov = np.loadtxt(io.StringIO(sources[prefix+"_covtot.txt"]["raw_utf8"]))
        blocks.append(cov[np.ix_(keep,keep)])
    assert np.array_equal(z, data["bao"]["z"])
    assert np.array_equal(mean, data["bao"]["B"])
    assert np.array_equal(block_diag(*blocks), data["bao"]["covariance"])


def run(input_path: Path) -> dict:
    data, zc, hc, ccov, zb, bao = load_inputs(input_path)
    bcov = np.array(data["bao"]["covariance"])
    checks = {}
    verify_sources(data)
    checks["original_source_hashes_and_marginal_covariance"] = True
    np.linalg.cholesky(ccov); np.linalg.cholesky(bcov)
    checks["positive_definite_covariances"] = True
    assert zc.min() < zb.min() and zb.max() < zc.max() and len(zc)==20 and len(zb)==4
    checks["frozen_selection_and_no_redshift_extrapolation"] = True
    fits = []
    for degree in (2, 1, 3):
        model = JointClock(zc,hc,ccov,zb,bao,bcov,degree)
        fits.append(model.profile())
    primary = fits[0]
    model = JointClock(zc,hc,ccov,zb,bao,bcov,2)
    theta = np.array(primary["parameters"])
    # Different initial kappa and coefficient perturbations; all optimize the
    # original-unit likelihood independently from the profile warm starts.
    repeats = []
    for k in (-2., -.4, .7, 2.):
        start = model.initial(k)
        repeats.append(model.fit(start))
    max_repeat = max(abs(r["chi2"]-primary["chi2"]) for r in repeats)
    assert max_repeat < 1e-8
    checks["independent_optimizer_start_repeatability"] = True
    # Analytic Jacobian against centered finite differences.
    fd = np.column_stack([(model.residual(theta+np.eye(len(theta))[j]*1e-6)
                           -model.residual(theta-np.eye(len(theta))[j]*1e-6))/2e-6
                          for j in range(len(theta))])
    jac_error = float(np.max(np.abs(fd-model.jacobian(theta))))
    assert jac_error < 2e-7
    checks["analytic_jacobian_finite_difference"] = True
    # Noiseless recovery at the real irregular sampling, for all predeclared
    # polynomial degrees and both signs of kappa.
    errors = []
    for degree in (1,2,3):
        m = JointClock(zc,hc,ccov,zb,bao,bcov,degree)
        for injected in (-.3, 0., .25):
            t = np.r_[np.log(67.), .7, [.25,-.1][:degree-1], 3.45, injected]
            y = m.predict(t)
            synth = JointClock(zc,y[:len(hc)],ccov,zb,y[len(hc):],bcov,degree)
            r = synth.fit()
            errors.append(abs(r["theta"][-1]-injected))
            assert r["chi2"] < 1e-15
    assert max(errors) < 1e-8
    checks["noiseless_recovery_all_degrees_and_both_signs"] = True
    # Independent constant calibration shifts both data and uncertainties;
    # scaling the observations alone would change their information content.
    calibration_errors = []
    for hscale,bscale in ((.7,1.3),(1.4,.8),(1.8,2.1)):
        scaled = JointClock(zc,hscale*hc,hscale**2*ccov,zb,bscale*bao,bscale**2*bcov,2)
        t = theta.copy(); t[0] += np.log(hscale); t[-2] += np.log(bscale)
        assert np.max(np.abs(scaled.residual(t)-model.residual(theta))) < 2e-12
        r = scaled.fit(scaled.initial(.5))
        calibration_errors.append(abs(r["theta"][-1]-theta[-1]))
        assert abs(r["chi2"]-primary["chi2"]) < 1e-8
    assert max(calibration_errors) < 2e-6
    checks["constant_calibration_invariance"] = True
    # A direct raw quadratic form independently checks Cholesky whitening.
    raw = model.predict(theta)-model.y
    chi_direct = float(raw @ np.linalg.solve(model.cov,raw))
    assert abs(chi_direct-primary["chi2"]) < 1e-10
    checks["raw_covariance_quadratic_form"] = True
    # Profile roots are checked by fresh nuisance minimizations from a distinct
    # start, not by interpolation of the plotting grid.
    root_errors = []
    for f in fits:
        m = JointClock(zc,hc,ccov,zb,bao,bcov,f["degree"])
        for level,delta in (("68",1.),("95",DELTA_95)):
            for k in f[f"kappa_profile_{level}"]:
                r=m.fit(m.initial(.4),fixed_kappa=k)
                root_errors.append(abs(r["chi2"]-f["chi2"]-delta))
    assert max(root_errors) < 2e-7
    checks["profile_interval_fresh_minimization"] = True
    # Independently obtained before this implementation: a separate program used
    # hardcoded published inputs, finite-difference least_squares derivatives,
    # and separate CC/BAO Cholesky blocks. This guards implementation regression;
    # agreement between algorithms is not physical-model validation.
    independent = {"method":"Independent hardcoded-input implementation; scipy least_squares with finite-difference derivatives and separate CC/BAO Cholesky blocks.",
                   "kappa":.103743000553,"chi2":8.739282772822511,
                   "kappa_profile_68":[-.100827361897,.318850221834],
                   "kappa_profile_95":[-.288124156834,.535946991993]}
    assert abs(primary["kappa"]-independent["kappa"]) < 2e-6
    assert abs(primary["chi2"]-independent["chi2"]) < 1e-8
    for key in ("kappa_profile_68","kappa_profile_95"):
        assert np.max(np.abs(np.array(primary[key])-independent[key])) < 1e-7
    checks["independent_finite_difference_fit_regression"] = True
    return {"operation_id":OPERATION_ID, "status":"CONDITIONAL_REAL_DATA_FIT",
            "scientific_scope":data["protocol"]["scope"],
            "covariance_assumptions":{"cc":"Diagonal quoted errors of the inherited rounded CC20 compilation; shared SPS/metallicity covariance omitted.",
                                      "bao":data["bao"]["cross_blocks"],
                                      "compression":"Published Gaussian BAO-only DMDH likelihoods, marginalized over transverse distances. Validity is conditional on the published BAO compression.",
                                      "intervals":"One-parameter profile thresholds, asymptotic likelihood interpretation; no Monte Carlo coverage calibration and no rescaling by reduced chi-square."},
            "input_sha256":digest(input_path), "script_sha256":digest(Path(__file__)),
            "frozen_protocol":data["protocol"], "primary":primary,
            "sensitivity":[f for f in fits if f["degree"]!=2],
            "checks":checks,"passed_checks":sum(checks.values()),
            "independent_reference":independent,
            "numerical_regressions":{"optimizer_max_delta_chi2":max_repeat,"jacobian_max_error":jac_error,
                                     "synthetic_max_kappa_error":max(errors),"calibration_max_kappa_change":max(calibration_errors),
                                     "profile_threshold_max_error":max(root_errors)},
            "runtime":{"python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__}}


def figure(result, input_path, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    data,zc,hc,ccov,zb,bao=load_inputs(input_path)
    primary=result["primary"]
    p=np.array(primary["parameters"])
    z=np.linspace(zc.min(),zc.max(),400); x=np.log1p(z)
    shape=p[1]*x+p[2]*x*x
    h=np.exp(p[0]+shape)
    zb_curve=np.linspace(zb.min(),zb.max(),300)
    xb_curve=np.log1p(zb_curve)
    b_curve=np.exp(p[-2]-p[1]*xb_curve-p[2]*xb_curve**2-p[-1]*xb_curve)
    plt.rcParams.update({"font.size":10,"axes.titlesize":12,"axes.labelsize":11})
    fig=plt.figure(figsize=(8.6,6.5))
    grid=fig.add_gridspec(2,2,height_ratios=(1.,1.1))
    ax=fig.add_subplot(grid[0,0])
    ax.errorbar(zc,hc,yerr=np.sqrt(np.diag(ccov)),fmt="o",ms=3.2,color="#286296",alpha=.8,label="CC observations")
    ax.plot(z,h,color="#286296",lw=1.7,label="Fitted $H_{\\rm CC}$ (degree 2)")
    ax.set(xlabel="Redshift $z$",ylabel=r"$H_{\rm CC}$ [km s$^{-1}$ Mpc$^{-1}$]",title="(a) Cosmic chronometers")
    ax.legend(fontsize=9,loc="upper left")
    ax.grid(alpha=.18)
    ax=fig.add_subplot(grid[0,1])
    ax.errorbar(zb,bao,yerr=np.sqrt(np.diag(data["bao"]["covariance"])),fmt="s",ms=4,
                color="#bc5d22",label="BAO-only observations")
    ax.plot(zb_curve,b_curve,color="#bc5d22",lw=1.7,label="Joint degree-2 fit")
    ax.set(xlabel="Redshift $z$",ylabel=r"$D_H/r_d$",title="(b) Radial BAO")
    ax.legend(fontsize=9); ax.grid(alpha=.18)
    ax=fig.add_subplot(grid[1,:])
    colors={1:"#808080",2:"#286296",3:"#bc5d22"}
    for fit in [*result["sensitivity"],primary]:
        ax.plot(fit["profile_grid_kappa"],fit["profile_grid_delta_chi2"],color=colors[fit["degree"]],
                lw=2 if fit["degree"]==2 else 1.2,label=f"Degree {fit['degree']}"+(" (primary)" if fit["degree"]==2 else ""))
    for value,label in ((1.,"68%"),(DELTA_95,"95%")):
        ax.axhline(value,color="black",ls=":",lw=.7)
        ax.text(.98,value+.12,label,ha="right",transform=ax.get_yaxis_transform(),fontsize=9)
    lo=min(f["kappa_profile_95"][0] for f in [primary,*result["sensitivity"]])
    hi=max(f["kappa_profile_95"][1] for f in [primary,*result["sensitivity"]])
    ax.set(xlim=(lo-.25,hi+.25),ylim=(0,7.),xlabel=r"Clock exponent $\kappa$",ylabel=r"Profile $\Delta\chi^2$")
    label_box={"facecolor":"white","edgecolor":"none","alpha":.97,"pad":2.5}
    ax.text(.025,.92,"(c) Calibration-free clock comparison",transform=ax.transAxes,
            fontsize=11,bbox=label_box)
    ax.text(.025,.70,r"$\widehat\kappa=0.104$, 68% interval $[-0.101,\,0.319]$"+"\n"
            +r"$\widehat\beta\,(q=2)=0.173$, 68% interval $[-0.168,\,0.531]$",
            transform=ax.transAxes,fontsize=9,linespacing=1.5,bbox=label_box)
    secondary=ax.secondary_xaxis("top",functions=(lambda k:5*k/3,lambda b:3*b/5))
    secondary.set_xlabel(r"$\beta_{\rm stel}=5\kappa/3$ (fixed $q=2$)",fontsize=10)
    ax.axvline(0,color="black",lw=.7,alpha=.4)
    ax.legend(fontsize=9,loc="upper right"); ax.grid(alpha=.18)
    fig.text(.5,.014,"20 CC + 4 BAO; free absolute calibration; diagonal CC errors; published radial BAO covariance.",ha="center",fontsize=8.5)
    fig.tight_layout(rect=(0,.035,1,1),h_pad=2.1)
    fig.savefig(output,bbox_inches="tight",metadata={"Title":"Observed relative-clock profile likelihood", "Subject":"Conditional CC plus radial BAO fit"})
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-artifacts",action="store_true")
    args=parser.parse_args()
    directory=Path(__file__).resolve().parent
    inputs=directory/"relative_clock_observational_inputs.json"
    result=run(inputs)
    print(json.dumps({"primary":{k:v for k,v in result["primary"].items() if not k.startswith("profile_grid") and k!="local_covariance_for_display"},
                      "sensitivity":[{k:f[k] for k in ("degree","kappa","kappa_profile_68","kappa_profile_95","chi2","nominal_dof")} for f in result["sensitivity"]],
                      "passed_checks":result["passed_checks"],"numerical_regressions":result["numerical_regressions"]},indent=2))
    if args.write_artifacts:
        (directory/"relative_clock_observations.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
        figure(result,inputs,directory/"fig4_relative_clock_test.pdf")


if __name__=="__main__":
    main()
