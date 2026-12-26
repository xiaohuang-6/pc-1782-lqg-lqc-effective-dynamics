#!/usr/bin/env python3
"""Tamper test suite for PC-1782 verifier (17 targeted negative controls)."""

from __future__ import annotations

import gzip
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Callable

REPO = Path(__file__).resolve().parent.parent


def run_verify(target: Path) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
    return subprocess.run(
        [sys.executable, "-B", str(target / "verify.py"), str(target)],
        capture_output=True,
        text=True,
        env=env,
    )


def update_manifest(root: Path, rel: str) -> None:
    import hashlib

    man_path = root / "MANIFEST.json"
    man = json.loads(man_path.read_text(encoding="utf-8"))
    if rel in man["files"]:
        b = (root / rel).read_bytes()
        man["files"][rel]["bytes"] = len(b)
        man["files"][rel]["sha256"] = hashlib.sha256(b).hexdigest()
        man_path.write_text(json.dumps(man, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def update_data_manifest(root: Path, key: str, rel: str) -> None:
    import hashlib

    dm_path = root / "data" / "data_manifest.json"
    dm = json.loads(dm_path.read_text(encoding="utf-8"))
    gz_b = (root / rel).read_bytes()
    raw_b = gzip.decompress(gz_b)
    dm[key]["gz_bytes"] = len(gz_b)
    dm[key]["gz_sha256"] = hashlib.sha256(gz_b).hexdigest()
    dm[key]["raw_bytes"] = len(raw_b)
    dm[key]["raw_sha256"] = hashlib.sha256(raw_b).hexdigest()
    dm_path.write_text(json.dumps(dm, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    update_manifest(root, "data/data_manifest.json")
    update_manifest(root, rel)


def mutate_converged(root: Path, fn: Callable[[dict], None]) -> None:
    p = root / "data" / "converged_results.json.gz"
    d = json.loads(gzip.decompress(p.read_bytes()).decode("utf-8"))
    fn(d)
    p.write_bytes(gzip.compress(json.dumps(d).encode("utf-8"), mtime=0))
    update_data_manifest(root, "converged_results.json.gz", "data/converged_results.json.gz")


def main() -> int:
    tests: list[tuple[str, Callable[[Path], None]]] = []

    def t01_archive_cpp_hash(r: Path) -> None:
        p = r / "archive" / "solve.cpp"
        p.write_text(p.read_text(encoding="utf-8") + "\n// tampered\n", encoding="utf-8")

    def t02_archive_gz_bitflip(r: Path) -> None:
        p = r / "archive" / "results_0.json.gz"
        b = bytearray(p.read_bytes())
        b[-10] ^= 0xFF
        p.write_bytes(bytes(b))

    def t03_archive_row_sentinel_leak(r: Path) -> None:
        import hashlib
        p = r / "archive" / "results_1.json.gz"
        d = json.loads(gzip.decompress(p.read_bytes()).decode("utf-8"))
        d["rows"][0][5] = -99.0
        raw = json.dumps(d).encode("utf-8")
        gz = gzip.compress(raw, mtime=0)
        p.write_bytes(gz)
        am_p = r / "archive" / "archive_manifest.json"
        am = json.loads(am_p.read_text(encoding="utf-8"))
        am["files"]["results_1.json"].update(raw_bytes=len(raw), raw_sha256=hashlib.sha256(raw).hexdigest(), gz_bytes=len(gz), gz_sha256=hashlib.sha256(gz).hexdigest())
        am_p.write_text(json.dumps(am, indent=2) + "\n", encoding="utf-8")
        update_manifest(r, "archive/results_1.json.gz")
        update_manifest(r, "archive/archive_manifest.json")

    def t04_archive_nan_injection(r: Path) -> None:
        import hashlib
        p = r / "archive" / "results_2.json.gz"
        d = json.loads(gzip.decompress(p.read_bytes()).decode("utf-8"))
        d["rows"][5][3] = float("nan")
        raw = json.dumps(d).encode("utf-8")
        gz = gzip.compress(raw, mtime=0)
        p.write_bytes(gz)
        am_p = r / "archive" / "archive_manifest.json"
        am = json.loads(am_p.read_text(encoding="utf-8"))
        am["files"]["results_2.json"].update(raw_bytes=len(raw), raw_sha256=hashlib.sha256(raw).hexdigest(), gz_bytes=len(gz), gz_sha256=hashlib.sha256(gz).hexdigest())
        am_p.write_text(json.dumps(am, indent=2) + "\n", encoding="utf-8")
        update_manifest(r, "archive/results_2.json.gz")
        update_manifest(r, "archive/archive_manifest.json")

    def t05_wrong_gamma_dl(r: Path) -> None:
        # Wrong multiplet degeneracy root 0.274067 instead of 0.237533
        mutate_converged(r, lambda d: d.__setitem__("gamma_DL", 0.274066858232830))

    def t06_flipped_alpha_sign(r: Path) -> None:
        mutate_converged(r, lambda d: d["mlqc_gamma_sweep"][2].__setitem__("alpha", -d["mlqc_gamma_sweep"][2]["alpha"]))

    def t07_wrong_rho_c_convention(r: Path) -> None:
        # APS 2006 factor-of-2 rho_c ~ 0.82 instead of AWE/LMS ~ 0.41
        mutate_converged(r, lambda d: d["mlqc_gamma_sweep"][2].__setitem__("rho_c", 2.0 * d["mlqc_gamma_sweep"][2]["rho_c"]))

    def t08_wrong_rk4_order_claim(r: Path) -> None:
        def mut(d: dict) -> None:
            for run in d["convergence_study"][0]["runs"]:
                if run["N"] == 16384:
                    run["order_D"] = 2.0
        mutate_converged(r, mut)

    def t09_violated_theorem6_bound(r: Path) -> None:
        mutate_converged(r, lambda d: d["mlqc_gamma_sweep"][2].__setitem__("m1_post_max_rel_vs_lqc", 0.25))

    def t10_mu_scaling_tamper(r: Path) -> None:
        def mut(d: dict) -> None:
            for row in d["mu_scaling_check"]:
                if abs(row["alpha"] + 0.5) < 1e-12:
                    row["ratio_ell8_over_ell1"] = 1.5
        mutate_converged(r, mut)

    def t11_han_liu_defect_tamper(r: Path) -> None:
        mutate_converged(r, lambda d: d["han_liu_mu_min_check"][2].__setitem__("ratio_min_num", 1.0))

    def t12_summary_claim_inflated(r: Path) -> None:
        p = r / "summary.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        d["claim"] = "full_solution"
        p.write_text(json.dumps(d, indent=2) + "\n", encoding="utf-8")
        update_manifest(r, "summary.json")

    def t13_citation_erratum_removed(r: Path) -> None:
        p = r / "proof.md"
        txt = p.read_text(encoding="utf-8").replace("Haunschild", "UnknownAuthor")
        p.write_text(txt, encoding="utf-8")
        update_manifest(r, "proof.md")

    def t14_unbalanced_dollar_latex(r: Path) -> None:
        p = r / "proof.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nUnbalanced $x test.\n", encoding="utf-8")
        update_manifest(r, "proof.md")

    def t15_summary_u_verlet_last_shard_only(r: Path) -> None:
        p = r / "summary.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        d["archive_audit"]["max_u_verlet_a_err"] = 1.028510610012745e-12
        p.write_text(json.dumps(d, indent=2) + "\n", encoding="utf-8")
        update_manifest(r, "summary.json")

    def t16_missing_1807_citation(r: Path) -> None:
        p = r / "proof.md"
        p.write_text(p.read_text(encoding="utf-8").replace("1807.05236", "0000.00000"), encoding="utf-8")
        update_manifest(r, "proof.md")

    def t17_missing_corichi_singh_0805(r: Path) -> None:
        p = r / "proof.md"
        p.write_text(p.read_text(encoding="utf-8").replace("0805.0136", "0000.00000"), encoding="utf-8")
        update_manifest(r, "proof.md")

    tests = [
        ("t01_archive_cpp_hash", t01_archive_cpp_hash),
        ("t02_archive_gz_bitflip", t02_archive_gz_bitflip),
        ("t03_archive_row_sentinel_leak", t03_archive_row_sentinel_leak),
        ("t04_archive_nan_injection", t04_archive_nan_injection),
        ("t05_wrong_gamma_dl", t05_wrong_gamma_dl),
        ("t06_flipped_alpha_sign", t06_flipped_alpha_sign),
        ("t07_wrong_rho_c_convention", t07_wrong_rho_c_convention),
        ("t08_wrong_rk4_order_claim", t08_wrong_rk4_order_claim),
        ("t09_violated_theorem6_bound", t09_violated_theorem6_bound),
        ("t10_mu_scaling_tamper", t10_mu_scaling_tamper),
        ("t11_han_liu_defect_tamper", t11_han_liu_defect_tamper),
        ("t12_summary_claim_inflated", t12_summary_claim_inflated),
        ("t13_citation_erratum_removed", t13_citation_erratum_removed),
        ("t14_unbalanced_dollar_latex", t14_unbalanced_dollar_latex),
        ("t15_summary_u_verlet_last_shard_only", t15_summary_u_verlet_last_shard_only),
        ("t16_missing_1807_citation", t16_missing_1807_citation),
        ("t17_missing_corichi_singh_0805", t17_missing_corichi_singh_0805),
    ]

    caught = 0
    for name, fn in tests:
        with tempfile.TemporaryDirectory() as td:
            dst = Path(td) / "repo"
            shutil.copytree(REPO, dst, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
            fn(dst)
            cp = run_verify(dst)
            if cp.returncode != 0:
                caught += 1
            else:
                print(f"TAMPER MISSED: {name}", file=sys.stderr)

    status = "PASS" if caught == len(tests) else "FAIL"
    print(json.dumps({"caught": caught, "status": status, "total": len(tests)}, sort_keys=True))
    return 0 if caught == len(tests) else 1


if __name__ == "__main__":
    sys.exit(main())
