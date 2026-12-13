"""Unit tests for the cross-validation harness."""

import unittest

from verify import (
    INF,
    floyd_warshall,
    load_matrix,
    parse_dart_distances,
    validate_path,
)
from pathlib import Path


class VerifyTests(unittest.TestCase):
    def test_floyd_warshall_on_line_graph(self):
        matrix = [
            [0, 5, INF],
            [5, 0, 2],
            [INF, 2, 0],
        ]
        dist = floyd_warshall(matrix)
        self.assertEqual(dist[0][2], 7)  # 0 -> 1 -> 2
        self.assertEqual(dist[0][1], 5)

    def test_load_matrix_replaces_minus_one_with_infinity(self):
        matrix = load_matrix(Path(__file__).resolve().parents[1] / "data" / "sample_network.txt")
        self.assertEqual(len(matrix), 10)
        self.assertEqual(matrix[0][0], 0)
        self.assertEqual(matrix[0][3], INF)

    def test_validate_path_accepts_and_rejects(self):
        matrix = [
            [0, 5, INF],
            [5, 0, INF],
            [INF, INF, 0],
        ]
        self.assertTrue(validate_path(matrix, [0, 1], 5))
        self.assertFalse(validate_path(matrix, [0, 2], 1))  # no edge
        self.assertFalse(validate_path(matrix, [0, 1], 4))  # wrong distance

    def test_parse_dart_output(self):
        sample = """Shortest paths from Node 0:
----------------------------------------------------------------------
Target   Distance     Path
----------------------------------------------------------------------
0       0           0
1       3           0 -> 2 -> 1
2       Unreachable No path
----------------------------------------------------------------------
Choose option:"""
        parsed = parse_dart_distances(sample)
        self.assertEqual(parsed[0], 0)
        self.assertEqual(parsed[1], 3)
        self.assertEqual(parsed[2], INF)


if __name__ == "__main__":
    unittest.main()
