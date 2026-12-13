#!/usr/bin/env python3
"""Cross-validation harness for the Dijkstra lab.

- Runs the repository's Python implementation on data/sample_network.txt.
- Compares every pair against an independent Floyd-Warshall oracle.
- Validates reconstructed paths (edges exist and sum to the reported distance).
- Optionally cross-checks the Dart implementation (skipped if dart is absent).
Exit code 0 only if all active checks pass.
"""
from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = REPO_ROOT / "data" / "sample_network.txt"
PY_IMPL = REPO_ROOT / "implementations" / "python" / "dijkstra.py"
DART_IMPL = REPO_ROOT / "implementations" / "dart" / "dijkstra.dart"
INF = float("inf")


def load_matrix(path: Path) -> list[list[float]]:
    rows: list[list[float]] = []
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        rows.append([INF if value == -1 else value for value in map(int, line.split())])
    return rows


def floyd_warshall(matrix: list[list[float]]) -> list[list[float]]:
    dist = [row[:] for row in matrix]
    n = len(dist)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                through_k = dist[i][k] + dist[k][j]
                if through_k < dist[i][j]:
                    dist[i][j] = through_k
    return dist


def load_python_implementation():
    spec = importlib.util.spec_from_file_location("dijkstra_py", PY_IMPL)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def validate_path(matrix: list[list[float]], path: list[int], distance: float) -> bool:
    if not path:
        return distance == INF
    total = 0
    for a, b in zip(path, path[1:]):
        weight = matrix[a][b]
        if weight == INF:
            return False
        total += weight
    return total == distance


def parse_dart_distances(output: str) -> dict[int, float]:
    distances: dict[int, float] = {}
    in_table = False
    for line in output.splitlines():
        if line.startswith("Shortest paths from Node"):
            in_table = True
            continue
        if not in_table:
            continue
        if line.startswith("---"):
            continue
        match = re.match(r"^(\d+)\s+(\d+|Unreachable)\s", line)
        if match:
            target = int(match.group(1))
            raw = match.group(2)
            distances[target] = INF if raw == "Unreachable" else int(raw)
        elif distances:
            break
    return distances


def run_dart_source(source: int) -> dict[int, float]:
    dart_exe = shutil.which("dart")
    if dart_exe is None:
        raise FileNotFoundError("dart SDK not found")
    # On Windows `dart` is a .bat wrapper that CreateProcess cannot run directly.
    if dart_exe.lower().endswith((".bat", ".cmd")):
        command = ["cmd", "/c", dart_exe, str(DART_IMPL)]
    else:
        command = [dart_exe, str(DART_IMPL)]
    result = subprocess.run(
        command,
        input=f"1\n{source}\n3\n",
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=120,
    )
    return parse_dart_distances(result.stdout)


def main() -> int:
    checks: list[tuple[str, str, str]] = []  # (name, status, detail)

    matrix = load_matrix(DATA_FILE)
    oracle = floyd_warshall(matrix)

    module = load_python_implementation()
    graph = module.Graph()
    graph.load_from_file(str(DATA_FILE))

    oracle_mismatches = 0
    path_failures = 0
    for source in range(module.NUM_NODES):
        distances, parent = graph.dijkstra(source)
        for target in range(module.NUM_NODES):
            if distances[target] != oracle[source][target]:
                oracle_mismatches += 1
            path = graph.reconstruct_path(parent, target)
            if distances[target] != INF and not validate_path(matrix, path, distances[target]):
                path_failures += 1

    pairs = module.NUM_NODES ** 2
    checks.append((
        "python vs floyd-warshall oracle",
        "PASS" if oracle_mismatches == 0 else "FAIL",
        f"{pairs - oracle_mismatches}/{pairs} pairs match",
    ))
    checks.append((
        "reconstructed paths valid",
        "PASS" if path_failures == 0 else "FAIL",
        f"{pairs - path_failures}/{pairs} paths valid",
    ))

    if shutil.which("dart"):
        dart_mismatches = 0
        dart_checked = 0
        for source in range(module.NUM_NODES):
            parsed = run_dart_source(source)
            if len(parsed) != module.NUM_NODES:
                dart_mismatches += module.NUM_NODES
                continue
            for target in range(module.NUM_NODES):
                dart_checked += 1
                if parsed[target] != oracle[source][target]:
                    dart_mismatches += 1
        checks.append((
            "dart vs oracle",
            "PASS" if dart_mismatches == 0 else "FAIL",
            f"{dart_checked - dart_mismatches}/{dart_checked} pairs match",
        ))
    else:
        checks.append(("dart vs oracle", "SKIP", "dart SDK not found"))

    checks.append(("cpp vs oracle", "SKIP", "no C++ toolchain on this machine"))

    lines = ["Dijkstra Lab - cross-validation", ""]
    for name, status, detail in checks:
        lines.append(f"[{status}] {name}: {detail}")
    overall = all(status != "FAIL" for _, status, _ in checks)
    lines += ["", f"RESULT: {'PASS' if overall else 'FAIL'}"]
    report = "\n".join(lines)
    print(report)
    (REPO_ROOT / "results" / "verification.txt").write_text(report + "\n", encoding="utf-8")
    return 0 if overall else 1


if __name__ == "__main__":
    sys.exit(main())
