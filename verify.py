"""Run local checks with assertions enabled and compare stored transcripts."""
import argparse
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
M = "marked-paths/checks"
P = "parabolic-paths/checks"

# Each tuple is (directory, transcript or None, commands in transcript order).
quick = [
    ("flips", "boxes.log", ["boxes.py"]),
    ("flips", "check.log", ["check.py"]),
    ("blowups", "check.log", ["check.py", "factor.py", "rates.py"]),
    ("stokes", "check.log", ["check.py"]),
    ("sections", "check.log", ["check.py", "trails.py", "chains.py"]),
    ("hu-special-correlator", None, ["check_correlator.py"]),
    ("conifold", "check.log", ["check.py"]),
    ("weighted", "check.log", ["check.py"]),
    ("archive", None, ["check_two_rows.py"]),
    ("archive", "check-results.txt", ["check_even.py", "check_mutations.py"]),
    ("virtual-schubert", "checks.txt", [
        "check_content.py", "check_flags.py", "check_schubert.py",
        "check_segre.py", "check_trace.py"]),
    ("g2", "restriction-tests.txt", [
        "restrict_flags.py --test", "restrict_flags.py g2-input.json"]),
    (P, "check_symplectic.log", ["check_symplectic.py"]),
    (M, "neighbours.log", ["neighbours.py 22"]),
    (M, "twist.log", ["twist.py 7 2 3 4 5 6"]),
]
extended = [
    ("toric-list", "paired.log", ["paired.py"]),
    ("toric-list", "check.log", ["four.py", "direct.py"]),
    ("toric-list", "boundary5.log", ["boundary.py 5"]),
    ("toric-list", "boundary6.log", ["boundary.py 6"]),
    ("toric-list", "dual6.log", ["six.py"]),
    ("toric-list", "supports7.log", ["supports7.py"]),
    ("toric-list", "compare_links.log", ["compare_links.py"]),
    ("flag-bundles", "grassmann.log", ["grassmann.py"]),
    ("flag-bundles", "projective.log", ["projective.py"]),
    ("flag-bundles", "check.log", ["check.py"]),
    ("sections", "perron.log", ["perron.py"]),
    ("sections", "diagonal.log", ["diagonal.py"]),
    ("sections", "factors.log", ["factors.py"]),
    ("sections", "fiber_bounds.log", ["fiber_bounds.py"]),
    ("sections", "coupled.log", ["coupled.py"]),
    ("conifold", "residue.log", ["residue.py"]),
    ("toric-bundles", "check.log", ["check.py"]),
    ("toric-bundles", "algebra.log", ["algebra.py"]),
    ("even-lines", "check.log", ["check.py"]),
    ("odd-lines", "check.log", ["check.py"]),
    ("odd-lines", "compare.log", ["compare.py"]),
    ("odd-lines", "relative.log", ["relative.py"]),
    ("products", "check.log", ["check.py"]),
    ("products", "origin.log", ["origin.py"]),
    ("products", "faces.log", ["faces.py"]),
    ("products", "hodge.log", ["hodge.py"]),
    ("products", "bounds.log", ["bounds.py"]),
    ("products", "missing.log", ["missing.py"]),
    ("homogeneous", "similitudes.log", ["similitudes.py"]),
    ("homogeneous", "schubert.log", ["schubert_checks.py"]),
    ("homogeneous", "sectors/check.log", ["sector_checks.py"]),
    ("homogeneous", "sectors/quadrangle.log", ["quadrangle.py"]),
    ("homogeneous", "check.log", ["recover.py", "match.py", "audit.py"]),
    ("toric-sections", "check.log", ["check.py", "contour.py"]),
    ("sector-blocks", "check.log", ["check.py"]),
    ("rank-six", "check.log", ["replay.py"]),
    ("rank-seven", "check.log", ["replay.py"]),
    ("discrete", "check.log", ["check.py"]),
    ("moduli", "check.log", ["check.py", "walls.py", "amplitudes.py"]),
    ("moduli", "split.log", ["split.py"]),
    ("moduli", "middle.log", ["middle.py"]),
    ("moduli", "bases.log", ["bases.py"]),
    ("lg6", "check.log", ["verify_lg.py --replay certificate.json"]),
    ("local-stokes", "elliptic.log", ["elliptic.py"]),
    ("local-stokes", "tubular.log", ["tubular.py"]),
    ("local-stokes", "normal-forms.log", ["normal-forms.py"]),
    ("local-stokes", "check.log", ["kernels.py"]),
    ("local-stokes", "exterior.log", ["exterior.py"]),
    ("anc", "flags45.log", ["flags45.py --replay certificates.json"]),
    ("block-rotation", "check.log", ["check.py"]),
    ("four-ten", "check.log", ["verify_four.py"]),
    ("three-ten", "check.log", ["verify_ig.py"]),
    ("three-ten", "spectra.log", ["spectra.py"]),
    ("rank-four", "check.log", ["certify.py", "bundles.py"]),
    ("parabolic-orbits", "check.log", ["check.py"]),
    ("complete-deformation", "a2.log", ["a2.py"]),
    ("complete-deformation", "check.log", ["check.py"]),
    ("quotient-flags", "check.log", ["check.py"]),
    ("graded-paths", "matching.log", ["matching.py"]),
    ("graded-paths", "audit_matching.log", ["audit_matching.py"]),
    ("graded-paths", "compare.log", ["layers.py --compare 2 3 4 5 6"]),
    ("graded-paths", "ranks.log", ["layers.py 7 8 9 10 11 12 13 14 15 16 17 18 19 20"]),
    ("graded-paths", "replay.log", ["replay.py 2 3 4 5 6 7 8 9 10"]),
    ("seven", "checks.txt", ["verify.py", "check_lg.py"]),
    ("flag-fibrations", "checks.txt", [
        "check_descent.py", "check_grass.py", "check_spinors.py",
        "check_character.py", "check_four.py", "check_twist.py",
        "check_points.py", "check_schubert.py"]),
    ("g2", "checks.txt", ["check_g2.py", "check_restrict.py", "check_scaling.py"]),
    *((P, f"{test}.log", [f"{test}.py"]) for test in (
        "check_type_a", "verify_svk", "verify_svk_b3", "check_og27", "check_two_steps")),
    (M, "windings.log", ["check_windings.py 2 3 4 5 6"]),
    (M, "explicit.log", ["explicit.py"]),
    (M, "plane.log", ["plane_order.py 2 3 4 5 6 7 8"]),
    (M, "paths.log", ["flag.py 2 3 4 5 6"]),
    (M, "seven.log", ["flag.py 7"]),
]

def run(directory, transcript, commands):
    folder = ROOT / directory
    label = f"{directory}/{transcript or commands[0]}"
    print(f"Running {label}", flush=True)
    output = []
    for command in commands:
        result = subprocess.run(
            [sys.executable, "-E", "-B", *command.split()],
            cwd=folder, stdout=subprocess.PIPE, text=True, encoding="utf-8",
            check=True,
        )
        output.append(result.stdout)
    if transcript is not None:
        expected = (folder / transcript).read_text(encoding="utf-8")
        actual = "".join(output)
        if expected != actual:
            diff = unified_diff(expected.splitlines(True), actual.splitlines(True),
                                fromfile=label, tofile="new output")
            sys.exit("".join(diff)[:2500])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="include the longer computations")
    parser.add_argument("--only", help="restrict to a path substring, including extended checks")
    args = parser.parse_args()
    jobs = quick + extended if args.full or args.only else quick
    if args.only:
        jobs = [j for j in jobs if args.only in f"{j[0]}/{j[1] or j[2][0]}"]
        if not jobs:
            parser.error("no matching check")
    for job in jobs:
        run(*job)
    print(f"Passed {len(jobs)} groups of finite checks.")
