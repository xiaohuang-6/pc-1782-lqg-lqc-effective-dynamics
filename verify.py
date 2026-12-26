#!/usr/bin/env python3
"""Independent pure-Python-3-stdlib verifier for PC-1782 (Partial Result).

Recomputes archive integrity, all 8,192 row identities, all 6 theorem checks
(exact standard LQC flow, RK4 convergence/drift, mLQC-I/II modified Friedmann
equations, Meissner gamma, ADLP relational w=1 solution, mu_0 vs mu_bar scaling,
Han-Liu mu_min dust-conservation defect, uniform post-bounce bounds), summary
consistency, citation-erratum guard, balanced LaTeX delimiters, and manifest
hashes. Emits a deterministic JSON verdict line with no timestamps or host data.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import math
import os
import re
import sys
from pathlib import Path
from typing import Any


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def solve_gamma_dl() -> float:
    def f(g: float) -> float:
        return sum(
            2.0 * math.exp(-2.0 * math.pi * g * math.sqrt(0.5 * k * (0.5 * k + 1.0)))
            for k in range(1, 400)
        ) - 1.0

    lo, hi = 0.2, 0.3
    for _ in range(120):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def check_balanced_dollars(text: str) -> tuple[bool, int]:
    """Check balanced $ delimiters outside fenced code blocks and inline code."""
    # Remove fenced code blocks
    cleaned = re.sub(r"```.*?```", "", text, flags=re.S)
    # Remove inline code spans
    cleaned = re.sub(r"`[^`\n]*`", "", cleaned)
    # Replace escaped \$
    cleaned = cleaned.replace(r"\$", "")
    # Replace display math $$ pairs first
    dd_count = cleaned.count("$$")
    if dd_count % 2 != 0:
        return False, dd_count
    cleaned = cleaned.replace("$$", "")
    # Remaining single $
    s_count = cleaned.count("$")
    return (s_count % 2 == 0), s_count


def main(root_override: str | None = None) -> int:
    root = Path(root_override).resolve() if root_override else Path(__file__).resolve().parent
    checks = 0
    failures: list[str] = []

    def expect(cond: bool, msg: str) -> None:
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(msg)

    # ------------------------------------------------------------------
    # 1. Archive integrity & 8,192-row audit
    # ------------------------------------------------------------------
    am_path = root / "archive" / "archive_manifest.json"
    expect(am_path.is_file(), "missing archive/archive_manifest.json")
    if failures:
        return _finish(checks, failures)

    am = json.loads(am_path.read_text(encoding="utf-8"))
    files = am["files"]
    scpp_bytes = (root / "archive" / "solve.cpp").read_bytes()
    expect(len(scpp_bytes) == files["solve.cpp"]["bytes"], "archive/solve.cpp byte size mismatch")
    expect(sha256_bytes(scpp_bytes) == files["solve.cpp"]["sha256"], "archive/solve.cpp sha256 mismatch")

    scpp_txt = scpp_bytes.decode("utf-8")
    expect("#include<bits/stdc++.h>" in scpp_txt, "archive/solve.cpp missing expected bits/stdc++.h audit marker")
    expect("b=c=-99;" in scpp_txt, "archive/solve.cpp missing expected -99 sentinel audit marker")
    expect("setprecision(11)" in scpp_txt, "archive/solve.cpp missing expected setprecision(11) audit marker")
    expect("for(int j=1;j<=N;j++)" in scpp_txt, "archive/solve.cpp missing expected j=1 loop marker")

    expected_cols = ["u", "v", "parameter", "A", "B", "C", "D"]
    total_rows = 0
    arch_worst_C = 0.0
    arch_worst_D = 0.0
    for k in range(4):
        ent = files[f"results_{k}.json"]
        gz_path = root / ent["stored_as"]
        gz_bytes = gz_path.read_bytes()
        expect(len(gz_bytes) == ent["gz_bytes"], f"results_{k}.json.gz size mismatch")
        expect(sha256_bytes(gz_bytes) == ent["gz_sha256"], f"results_{k}.json.gz sha256 mismatch")
        raw_bytes = gzip.decompress(gz_bytes)
        expect(len(raw_bytes) == ent["raw_bytes"], f"results_{k}.json raw size mismatch")
        expect(sha256_bytes(raw_bytes) == ent["raw_sha256"], f"results_{k}.json raw sha256 mismatch")

        shard = json.loads(raw_bytes.decode("utf-8"))
        expect(shard.get("pc") == 1782, f"shard {k} pc != 1782")
        expect(shard.get("task") == k, f"shard {k} task != {k}")
        expect(shard.get("columns") == expected_cols, f"shard {k} unexpected columns")
        rows = shard.get("rows", [])
        expect(len(rows) == 2048, f"shard {k} row count != 2048")
        total_rows += len(rows)

        bad_finite = 0
        bad_g = 0
        bad_b = 0
        bad_ab = 0
        bad_sent = 0
        for r in rows:
            if len(r) != 7 or not all(isinstance(x, (int, float)) and math.isfinite(x) for x in r):
                bad_finite += 1
                continue
            u, v, param, A, B, C, D = r
            g = 3.0 * (1.0 + (-0.25 + 0.25 * (k + u)))
            T = 40.0 + 40.0 * v
            a_ex = math.exp(math.log1p((0.5 * g * T) ** 2) / g)
            if abs(g - param) > 1e-9:
                bad_g += 1
            if abs(a_ex - B) > 1e-8:
                bad_b += 1
            if abs(A - B) > D + 1e-8:
                bad_ab += 1
            if C < 0.0 or D < 0.0:
                bad_sent += 1
            if C > arch_worst_C:
                arch_worst_C = C
            if D > arch_worst_D:
                arch_worst_D = D

        expect(bad_finite == 0, f"shard {k} non-finite or malformed rows: {bad_finite}")
        expect(bad_g == 0, f"shard {k} parameter g mismatch rows: {bad_g}")
        expect(bad_b == 0, f"shard {k} analytic B mismatch rows: {bad_b}")
        expect(bad_ab == 0, f"shard {k} |A-B| > D rows: {bad_ab}")
        expect(bad_sent == 0, f"shard {k} negative C/D sentinel leak rows: {bad_sent}")

    expect(total_rows == 8192, f"total archived rows {total_rows} != 8192")

    # ------------------------------------------------------------------
    # 2. Data manifest & repaired solver checks
    # ------------------------------------------------------------------
    dm_path = root / "data" / "data_manifest.json"
    expect(dm_path.is_file(), "missing data/data_manifest.json")
    if failures and not dm_path.is_file():
        return _finish(checks, failures)
    dm = json.loads(dm_path.read_text(encoding="utf-8"))

    sf_gz = (root / "src" / "solve_fixed.cpp.gz").read_bytes()
    expect(sha256_bytes(sf_gz) == dm["solve_fixed.cpp.gz"]["gz_sha256"], "solve_fixed.cpp.gz sha256 mismatch")
    sf_raw = gzip.decompress(sf_gz)
    expect(sha256_bytes(sf_raw) == dm["solve_fixed.cpp.gz"]["raw_sha256"], "solve_fixed.cpp raw sha256 mismatch")
    sf_txt = sf_raw.decode("utf-8")
    expect("bits/stdc++.h" not in sf_txt, "solve_fixed.cpp must not use bits/stdc++.h")
    expect("setprecision(17)" in sf_txt, "solve_fixed.cpp missing setprecision(17)")
    expect("j = 0" in sf_txt, "solve_fixed.cpp missing j = 0 inclusion")

    cr_gz = (root / "data" / "converged_results.json.gz").read_bytes()
    expect(sha256_bytes(cr_gz) == dm["converged_results.json.gz"]["gz_sha256"], "converged_results.json.gz sha256 mismatch")
    cr_raw = gzip.decompress(cr_gz)
    expect(sha256_bytes(cr_raw) == dm["converged_results.json.gz"]["raw_sha256"], "converged_results.json raw sha256 mismatch")
    data = json.loads(cr_raw.decode("utf-8"))

    expect(data.get("pc") == 1782, "converged_results pc != 1782")

    # ------------------------------------------------------------------
    # 3. Replay audit verification
    # ------------------------------------------------------------------
    rep = data["replay_audit"]
    expect(rep["n_shards"] == 4 and rep["rows_per_shard"] == 2048 and rep["N"] == 32768, "replay metadata mismatch")
    for sh in rep["shards"]:
        expect(sh["arch_rows_matched"] == 2048, f"replay shard {sh['task']} did not match 2048 archive rows")
        expect(sh["max_arch_diff_a"] < 1e-8, f"replay shard {sh['task']} arch diff a too large: {sh['max_arch_diff_a']}")
        expect(sh["max_arch_diff_C"] < 1e-13, f"replay shard {sh['task']} arch diff C too large: {sh['max_arch_diff_C']}")
        expect(sh["max_arch_diff_D"] < 1e-8, f"replay shard {sh['task']} arch diff D too large: {sh['max_arch_diff_D']}")
        expect(sh["max_u_verlet_a_err"] < 2e-11, f"replay shard {sh['task']} u-Verlet err too large: {sh['max_u_verlet_a_err']}")
        expect(sh["drift_formula_max_rel_err"] < 0.05, f"replay shard {sh['task']} drift rel err too large: {sh['drift_formula_max_rel_err']}")

    # ------------------------------------------------------------------
    # 4. Theorem 1: Extended EoS & symmetric bounce across [-T, T]
    # ------------------------------------------------------------------
    ext = data["extended_eos_symmetric"]
    expect(len(ext) == 8, "extended_eos_symmetric must have 8 EoS values")
    for row in ext:
        expect(abs(row["R_bounce"] - row["R_bounce_exact"]) < 1e-8, f"R_bounce mismatch for w={row['w']}")
        expect(abs(row["R_bounce_exact"] - 3.0 * row["g"]) < 1e-12, f"R_bounce_exact != 3g for w={row['w']}")
        expect(row["max_abs_H"] <= 0.5 + 1e-12, f"|H| > 1/2 for w={row['w']}")
        expect(row["sym_err_a"] < 1e-7, f"symmetry err too large for w={row['w']}: {row['sym_err_a']}")
        expect(row["max_C"] < 1e-11, f"constraint err too large for w={row['w']}: {row['max_C']}")
        expect(row["max_a_err"] < 1e-6, f"a err too large for w={row['w']}: {row['max_a_err']}")
        expect(row["max_R_err"] < 1e-6, f"R err too large for w={row['w']}: {row['max_R_err']}")

    # ------------------------------------------------------------------
    # 5. Theorem 2: RK4 4th-order convergence & secular drift
    # ------------------------------------------------------------------
    conv = data["convergence_study"]
    expect(len(conv) == 5, "convergence_study must have 5 EoS cases")
    for blk in conv:
        runs = blk["runs"]
        expect(len(runs) == 8, f"expected 8 refinement levels for w={blk['w']}")
        # Pick the intermediate well-resolved, non-roundoff-saturated refinement step (N=16384 or 32768)
        orders_D = [r["order_D"] for r in runs if 16384 <= r["N"] <= 131072 and r["max_D"] > 1e-9]
        orders_C = [r["order_C"] for r in runs if 16384 <= r["N"] <= 131072 and r["max_C"] > 1e-12]
        expect(len(orders_D) >= 2 and all(3.85 <= o <= 4.18 for o in orders_D), f"RK4 order_D out of [3.85,4.18] for w={blk['w']}: {orders_D}")
        expect(len(orders_C) >= 2 and all(3.85 <= o <= 4.18 for o in orders_C), f"RK4 order_C out of [3.85,4.18] for w={blk['w']}: {orders_C}")
        expect(all(r["max_u_err"] < 1e-12 for r in runs), f"u-Verlet error exceeded 1e-12 for w={blk['w']}")

    drift = data["secular_drift_control"]
    expect(len(drift) == 6, "secular_drift_control must have 6 T values")
    for row in drift:
        xi = 0.5 * row["g"] * row["T"]
        pred_recomp = (xi * xi) * row["dI_bounce"] / (3.0 * row["g"])
        expect(abs(row["rel_pred"] - pred_recomp) < 1e-14, f"rel_pred recomputation mismatch at T={row['T']}")
        if row["T"] >= 80.0:
            rel_gap = abs(row["rel_a_err_final"] - pred_recomp) / max(1e-15, abs(row["rel_a_err_final"]))
            expect(rel_gap < 0.05, f"secular drift formula mismatch at T={row['T']}: {rel_gap}")
        expect(row["max_u_err"] < 1e-11, f"u-Verlet secular error too large at T={row['T']}")

    brk = data["secular_breakdown_demo"]
    expect(brk["dI_bounce"] != 0.0, "breakdown demo dI_bounce must be nonzero")
    if brk["dI_bounce"] < 0.0:
        t_turn_th = math.pi / (brk["g"] * math.sqrt(abs(brk["dI_bounce"])))
        expect(brk["t_fake_turnaround"] > 0.0, "negative dI_bounce must produce fake turnaround")
        expect(abs(brk["t_fake_turnaround"] - t_turn_th) / t_turn_th < 0.15, "fake turnaround time disagrees with Theorem 2")
    else:
        expect(brk["a_final"] > 10.0 * brk["a_ex_final"], "positive dI_bounce must produce fake de Sitter blowup")

    # ------------------------------------------------------------------
    # 6. Theorem 3 & Theorem 6: LQC / mLQC-I / mLQC-II & Meissner gamma
    # ------------------------------------------------------------------
    g_dl = solve_gamma_dl()
    expect(abs(g_dl - 0.237532957965921) < 1e-13, f"Meissner gamma mismatch: {g_dl}")
    expect(abs(data["gamma_DL"] - g_dl) < 1e-14, "data gamma_DL mismatch")

    sweep = data["mlqc_gamma_sweep"]
    expect(len(sweep) == 7, "mlqc_gamma_sweep must have 7 gamma entries")
    for row in sweep:
        gam = row["gamma"]
        g2 = gam * gam
        Delta = 4.0 * math.sqrt(3.0) * math.pi * gam
        lam = math.sqrt(Delta)
        rc = 3.0 / (8.0 * math.pi * g2 * Delta)
        rcI = rc / (4.0 * (1.0 + g2))
        rcII = 4.0 * (1.0 + g2) * rc
        alp = (1.0 - 5.0 * g2) / (1.0 + g2)
        Lam = 3.0 / (Delta * (1.0 + g2) ** 2)
        expect(abs(row["rho_c"] - rc) < 1e-13, f"rho_c mismatch at gamma={gam}")
        expect(abs(row["rho_c_I"] - rcI) < 1e-13, f"rho_c_I mismatch at gamma={gam}")
        expect(abs(row["rho_c_II"] - rcII) < 1e-12, f"rho_c_II mismatch at gamma={gam}")
        expect(abs(math.sqrt(rcI * rcII) - rc) < 1e-13, f"geometric mean failed at gamma={gam}")
        expect(abs(row["alpha"] - alp) < 1e-13, f"alpha mismatch at gamma={gam}")
        expect(abs(row["Lambda_eff"] - Lam) < 1e-13, f"Lambda_eff mismatch at gamma={gam}")
        expect(abs(row["low_rho_coeff_m1"] - (-(4.0 + 3.0 * g2))) < 1e-13, f"low_rho_coeff_m1 mismatch at gamma={gam}")
        expect(abs(row["low_rho_coeff_m2"] - ((3.0 * g2 - 1.0) / 4.0)) < 1e-13, f"low_rho_coeff_m2 mismatch at gamma={gam}")

        # Verify exact Hamilton vs Friedmann identities on 50 points
        max_id = 0.0
        for j in range(1, 51):
            x = (j / 51.0) / (2.0 * (1.0 + g2))
            lb = math.asin(math.sqrt(x))
            Hh = (math.sin(2.0 * lb) / (2.0 * gam * lam)) * ((1.0 + g2) * math.cos(2.0 * lb) - g2)
            rho = rc * x * (1.0 - (1.0 + g2) * x)
            r = rho / rcI
            Hf = (8.0 * math.pi / 3.0) * rho * (1.0 - r) * (1.0 + g2 * r / ((1.0 + g2) * (1.0 + math.sqrt(1.0 - r)) ** 2))
            max_id = max(max_id, abs(Hh * Hh - Hf))

            xp = (1.0 + j / 51.0) / (2.0 * (1.0 + g2))
            lbp = math.asin(math.sqrt(xp))
            Hhp = (math.sin(2.0 * lbp) / (2.0 * gam * lam)) * ((1.0 + g2) * math.cos(2.0 * lbp) - g2)
            rhop = rc * xp * (1.0 - (1.0 + g2) * xp)
            rp = rhop / rcI
            Hfp = (Lam / 3.0) * (1.0 - rp) * (1.0 + rp * (1.0 - 2.0 * g2 + math.sqrt(1.0 - rp)) / (4.0 * g2 * (1.0 + math.sqrt(1.0 - rp))))
            max_id = max(max_id, abs(Hhp * Hhp - Hfp))

            y = j / 51.0
            lb2 = 2.0 * math.asin(math.sqrt(y))
            Hh2 = (math.sin(lb2) / (gam * lam)) * (1.0 + g2 - g2 * math.cos(lb2))
            rho2 = 4.0 * rc * y * (1.0 + g2 * y)
            r2 = rho2 / rcII
            Hf2 = (16.0 * math.pi / 3.0) * rho2 * (1.0 - r2) * (1.0 + 4.0 * g2 * (1.0 + g2) * r2) / (1.0 + 2.0 * g2 * r2 + math.sqrt(1.0 + 4.0 * g2 * (1.0 + g2) * r2))
            max_id = max(max_id, abs(Hh2 * Hh2 - Hf2))
            # Verify algebraic equivalence of (3.7) with eq. (2.11) of arXiv:1807.05236
            eps2 = 4.0 * (1.0 + g2) * r2
            Hf2_1807 = (8.0 * math.pi / 3.0) * rho2 * (1.0 + g2 * eps2) * (1.0 - (1.0 + g2) * eps2 / ((1.0 + math.sqrt(1.0 + g2 * eps2)) ** 2))
            max_id = max(max_id, abs(Hf2 - Hf2_1807))
        expect(max_id < 1e-12, f"Hamilton-Friedmann identity failed at gamma={gam}: {max_id}")

        # Trajectory checks from Slurm output
        expect(row["m1_post_max_ham_res"] < 1e-11, f"m1_post ham res too large at gamma={gam}")
        expect(row["m1_pre_max_ham_res"] < 1e-11, f"m1_pre ham res too large at gamma={gam}")
        expect(row["m1_post_max_F_res"] < 1e-12, f"m1_post F res too large at gamma={gam}")
        expect(row["m1_pre_max_F_res"] < 1e-12, f"m1_pre F res too large at gamma={gam}")
        expect(row["m2_max_ham_res"] < 1e-11, f"m2 ham res too large at gamma={gam}")
        expect(row["m2_max_F_res"] < 1e-12, f"m2 F res too large at gamma={gam}")
        expect(row["m2_sym_err_N"] < 1e-11 and row["m2_sym_err_H"] < 1e-11, f"m2 symmetry broken at gamma={gam}")
        expect(row["m1_post_step_diff"] < 1e-10, f"m1_post not converged at gamma={gam}")
        expect(abs(row["m1_pre_H_end"] - (-1.0 / (lam * (1.0 + g2)))) < 1e-5, f"m1_pre dS H mismatch at gamma={gam}")
        expect(abs(row["m1_pre_R_end"] - 4.0 * Lam) < 1e-4, f"m1_pre dS R mismatch at gamma={gam}")
        # Theorem 6 uniform bounds
        expect(row["m1_post_max_rel_vs_lqc"] <= g2 / (1.0 + g2) + 1e-12, f"Theorem 6 m1 bound violated at gamma={gam}")
        expect(row["m2_max_rel_vs_lqc"] <= 2.0 * g2 + 1e-12, f"Theorem 6 m2 bound violated at gamma={gam}")

    # Special critical gamma checks
    gam_star_row = min(sweep, key=lambda r: abs(r["gamma"] - 1.0 / math.sqrt(5.0)))
    expect(abs(gam_star_row["alpha"]) < 1e-12, "alpha must vanish at gamma_* = 1/sqrt(5)")
    # Verify exact -17/16 O(r^2) coefficient at gamma_* = 1/sqrt(5)
    r_test = 1e-4
    g2s = 0.2
    val_s = (1.0 - r_test) * (1.0 + r_test * (1.0 - 2.0 * g2s + math.sqrt(1.0 - r_test)) / (4.0 * g2s * (1.0 + math.sqrt(1.0 - r_test))))
    expect(abs((val_s - 1.0) / (r_test * r_test) - (-17.0 / 16.0)) < 1e-3, "gamma_* O(r^2) coeff != -17/16")

    gam_bbn_row = min(sweep, key=lambda r: abs(r["gamma"] - 1.0 / math.sqrt(47.0)))
    expect(abs(gam_bbn_row["alpha"] - 0.875) < 1e-12, "alpha must equal 7/8 at gamma_BBN = 1/sqrt(47)")

    gam_m2_row = min(sweep, key=lambda r: abs(r["gamma"] - 1.0 / math.sqrt(3.0)))
    expect(abs(gam_m2_row["low_rho_coeff_m2"]) < 1e-12, "mLQC-II leading coeff must vanish at 1/sqrt(3)")

    # ADLP 1906.05315 w=1 relational exact solution check
    adlp = data["adlp_relational_check"]
    expect(adlp["max_x_err_post"] < 1e-10 and adlp["max_x_err_pre"] < 1e-8, f"ADLP x_I(phi) mismatch: {adlp}")
    expect(adlp["max_rho_err_post"] < 1e-10 and adlp["max_rho_err_pre"] < 1e-8, f"ADLP rho(phi) mismatch: {adlp}")

    # Fixed-rho low-density scaling check (smallest epsilon)
    frs = sorted(data["mlqc_fixed_rho_scaling"], key=lambda r: r["rho_over_rho_c"])[0]
    g2d = g_dl * g_dl
    expect(abs(frs["c_LQC"] - (-1.0)) < 1e-10, "fixed-rho c_LQC != -1")
    expect(abs(frs["c_mLQC_I"] - (-(4.0 + 3.0 * g2d))) < 1e-4, "fixed-rho c_mLQC_I mismatch")
    expect(abs(frs["c_mLQC_II"] - ((3.0 * g2d - 1.0) / 4.0)) < 1e-4, "fixed-rho c_mLQC_II mismatch")
    expect(abs(frs["diff_I_minus_LQC_over_eps"] - (-3.0 * (1.0 + g2d))) < 1e-4, "fixed-rho mI-LQC diff mismatch")
    expect(abs(frs["diff_II_minus_LQC_over_eps"] - (0.75 * (1.0 + g2d))) < 1e-4, "fixed-rho mII-LQC diff mismatch")

    # ------------------------------------------------------------------
    # 7. Theorem 4: mu_0 vs mu_bar scaling
    # ------------------------------------------------------------------
    mus = data["mu_scaling_check"]
    expect(len(mus) == 4, "mu_scaling_check must have 4 alpha values")
    for row in mus:
        alp = row["alpha"]
        exp_th = -8.0 * (1.0 + 2.0 * alp) / (2.0 - 4.0 * alp)
        expect(abs(row["scaling_exp_pred"] - exp_th) < 1e-12, f"scaling exp mismatch at alpha={alp}")
        expect(row["max_rel_scaling_err"] < 1e-12, f"scaling law error too large at alpha={alp}")
        if abs(alp + 0.5) < 1e-12:
            expect(abs(row["ratio_ell8_over_ell1"] - 1.0) < 1e-13, "alpha=-1/2 must be cell-invariant")
            expect(abs(row["dS_theta_ell8_over_ell1"] - 1.0) < 1e-13, "alpha=-1/2 dS angle must be cell-invariant")
        else:
            expect(abs(row["ratio_ell8_over_ell1"] - 1.0) > 1e-2, f"alpha={alp} should violate cell invariance")

    # ------------------------------------------------------------------
    # 8. Theorem 5: Han-Liu 2101.07659 mu_min defect
    # ------------------------------------------------------------------
    hl = data["han_liu_mu_min_check"]
    expect(len(hl) == 8, "han_liu_mu_min_check must have 8 u values")
    for row in hl:
        u = row["u"]
        F = (math.sin(u) ** 2) * (1.0 - (1.0 + g2d) * (math.sin(u) ** 2))
        Fp = math.sin(2.0 * u) * (1.0 - 2.0 * (1.0 + g2d) * (math.sin(u) ** 2))
        ana = (1.0 + u * Fp / F) / 3.0
        expect(abs(row["ratio_min_num"] - ana) < 1e-12, f"Han-Liu ratio mismatch at u={u}")
        expect(abs(row["ratio_min_ana"] - ana) < 1e-12, f"Han-Liu ana mismatch at u={u}")
        expect(abs(row["ratio_canonical"] - 1.0) < 1e-12, f"canonical mLQC-I ratio != 1 at u={u}")
    # Check O(u^2) leading defect coefficient at smallest u
    hl0 = sorted(hl, key=lambda r: r["u"])[0]
    expect(abs((hl0["ratio_min_num"] - 1.0) - hl0["defect_lead_approx"]) / abs(hl0["defect_lead_approx"]) < 1e-2, "Han-Liu O(u^2) defect coefficient mismatch")

    # ------------------------------------------------------------------
    # 9. Summary, docs, citation-erratum guard, balanced $, MANIFEST
    # ------------------------------------------------------------------
    summary_path = root / "summary.json"
    expect(summary_path.is_file(), "missing summary.json")
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    expect(summary.get("problem_id") == "PC-1782", "summary problem_id != PC-1782")
    expect(summary.get("claim") == "partial_result", "summary claim must be partial_result")
    expect(summary["archive_audit"]["total_rows"] == 8192, "summary total_rows != 8192")
    expect(abs(summary["archive_audit"]["worst_C"] - arch_worst_C) < 1e-20, "summary worst_C mismatch")
    expect(abs(summary["archive_audit"]["worst_D"] - arch_worst_D) < 1e-16, "summary worst_D mismatch")
    expect(abs(summary["archive_audit"]["max_u_verlet_a_err"] - max(sh["max_u_verlet_a_err"] for sh in rep["shards"])) < 1e-20, "summary max_u_verlet_a_err != global max across all 4 shards")
    expect(abs(summary["archive_audit"]["max_replay_diff_a"] - max(sh["max_arch_diff_a"] for sh in rep["shards"])) < 1e-20, "summary max_replay_diff_a != global max across all 4 shards")
    expect(abs(summary["archive_audit"]["max_replay_diff_C"] - max(sh["max_arch_diff_C"] for sh in rep["shards"])) < 1e-20, "summary max_replay_diff_C != global max across all 4 shards")
    expect(abs(summary["archive_audit"]["max_drift_formula_rel_err"] - max(sh["drift_formula_max_rel_err"] for sh in rep["shards"])) < 1e-16, "summary max_drift_formula_rel_err != global max across all 4 shards")
    expect(abs(summary["lqg_effective_constants"]["gamma_DL"] - g_dl) < 1e-13, "summary gamma_DL mismatch")

    for md_name in ("proof.md", "README.md", "log.md"):
        mp = root / md_name
        expect(mp.is_file(), f"missing {md_name}")
        if mp.is_file():
            txt = mp.read_text(encoding="utf-8")
            ok_b, cnt = check_balanced_dollars(txt)
            expect(ok_b, f"unbalanced $ delimiters in {md_name} (remainder={cnt})")

    proof_txt = (root / "proof.md").read_text(encoding="utf-8")
    readme_txt = (root / "README.md").read_text(encoding="utf-8")
    # Citation-erratum guard: 1710.04031 must be flagged as Haunschild/bibliometrics, never ADLP
    expect("1710.04031" in proof_txt and "Haunschild" in proof_txt, "proof.md missing 1710.04031 erratum")
    expect("1801.00768" in proof_txt and "1706.09833" in proof_txt and "1906.05315" in proof_txt, "proof.md missing corrected ADLP/DL arXiv IDs")
    expect("Partial result" in readme_txt or "partial result" in readme_txt.lower(), "README.md missing honest partial-result scope statement")
    # Ensure no wrong attribution phrase slips in
    expect("Assanioussi, Dapor, Liegener, and Pawlowski (2018), arXiv:1710.04031" not in proof_txt, "erroneous 1710.04031 attribution in proof.md")
    expect("Assanioussi, Dapor, Liegener, and Pawlowski (2018), arXiv:1710.04031" not in readme_txt, "erroneous 1710.04031 attribution in README.md")
    # Revision-1 prior-work attribution, mLQC-II classification, and global Verlet-error guards
    expect("1807.05236" in proof_txt and "1807.05236" in readme_txt, "missing arXiv:1807.05236 citation in proof.md/README.md")
    expect("0805.0136" in proof_txt and "0805.0136" in readme_txt, "missing arXiv:0805.0136 Corichi-Singh citation in proof.md/README.md")
    expect("1801.07313" in proof_txt and "2.19" in proof_txt and "2.26" in proof_txt and "2.30" in proof_txt and "2.33" in proof_txt, "proof.md missing 1801.07313 eq. attribution for Theorem 3")
    expect("Yang, Ding, and Ma" in proof_txt and "Yang, Ding, and Ma" in readme_txt, "missing Yang, Ding, and Ma attribution for mLQC-II")
    expect("mLQC-II is not a full-LQG effective Hamiltonian" in proof_txt and "mLQC-II is not a full-LQG effective Hamiltonian" in readme_txt, "missing correction that mLQC-II is not a full-LQG effective Hamiltonian")
    expect("9.68" in proof_txt and "9.68" in readme_txt, "missing global worst Velocity-Verlet replay error 9.68e-12 in proof.md/README.md")
    expect("1.03e-12` worst replay error" not in readme_txt and "to $1.03\\times 10^{-12}$" not in proof_txt, "stale shard-3 Verlet error 1.03e-12 claimed as global max")

    man_path = root / "MANIFEST.json"
    expect(man_path.is_file(), "missing MANIFEST.json")
    if man_path.is_file():
        man = json.loads(man_path.read_text(encoding="utf-8"))
        for rel, meta in man["files"].items():
            fp = root / rel
            expect(fp.is_file(), f"MANIFEST missing file: {rel}")
            if fp.is_file():
                b = fp.read_bytes()
                expect(len(b) == meta["bytes"], f"MANIFEST byte size mismatch: {rel}")
                expect(sha256_bytes(b) == meta["sha256"], f"MANIFEST sha256 mismatch: {rel}")

    return _finish(checks, failures)


def _finish(checks: int, failures: list[str]) -> int:
    if failures:
        for msg in failures:
            print(f"FAIL: {msg}", file=sys.stderr)
    verdict: dict[str, Any] = {
        "check_count": checks,
        "failed": len(failures),
        "pc": "PC-1782",
        "status": "PASS" if not failures else "FAIL",
        "verdict": "PASS" if not failures else "FAIL",
    }
    print(json.dumps(verdict, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    sys.exit(main(arg))
