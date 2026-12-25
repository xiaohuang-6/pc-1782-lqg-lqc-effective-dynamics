#!/usr/bin/env bash
# Sanitized reproducible build and run script for solve_fixed.cpp.
# Compiles src/solve_fixed.cpp.gz with strict C++17 warnings and runs the full
# audit + convergence + mLQC-I/II + mu_0/mubar + Han-Liu verification suite.
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WORK_DIR="${WORK_DIR:-$(mktemp -d)}"
trap 'if [[ "${KEEP_WORK:-0}" != "1" ]]; then rm -rf "$WORK_DIR"; fi' EXIT

mkdir -p "$WORK_DIR/arch"
cp "$REPO_ROOT/archive/solve.cpp" "$WORK_DIR/arch/solve.cpp"
for k in 0 1 2 3; do
  gzip -dc "$REPO_ROOT/archive/results_${k}.json.gz" > "$WORK_DIR/arch/results_${k}.json"
done
gzip -dc "$REPO_ROOT/src/solve_fixed.cpp.gz" > "$WORK_DIR/solve_fixed.cpp"

CXX="${CXX:-g++}"
CXXFLAGS="${CXXFLAGS:--O3 -std=c++17 -Wall -Wextra -Wpedantic -fopenmp}"
"$CXX" $CXXFLAGS "$WORK_DIR/solve_fixed.cpp" -o "$WORK_DIR/solve_fixed"

"$WORK_DIR/solve_fixed" \
  --archive-dir "$WORK_DIR/arch" \
  --out "$WORK_DIR/converged_results.json"

echo "Generated: $WORK_DIR/converged_results.json"
if [[ "${WRITE_DATA:-0}" == "1" ]]; then
  gzip -n -9 -c "$WORK_DIR/converged_results.json" > "$REPO_ROOT/data/converged_results.json.gz"
  echo "Updated: $REPO_ROOT/data/converged_results.json.gz"
fi
