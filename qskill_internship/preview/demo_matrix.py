"""Slab 1 Task 3 preview: runs the Matrix Operations Tool with sample inputs,
showcasing each operation without typing anything.

Run:
    python demo_matrix.py
"""
import io
import os
import sys

BASE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "slab1", "task3_matrix_tool",
)
sys.path.insert(0, BASE)
import matrix_tool

DEMOS = [
    ("Addition (A + B)", "2 2\n1 2\n3 4\nadd\n2 2\n5 6\n7 8\n"),
    ("Matrix Multiplication (A @ B)", "2 2\n1 2\n3 4\nmul\n2 2\n5 6\n7 8\n"),
    ("Transpose (A^T)", "2 3\n1 2 3\n4 5 6\ntrans\n"),
    ("Determinant", "3 3\n4 7 2\n3 6 1\n2 5 3\ndet\n"),
    ("Inverse", "2 2\n4 7\n2 6\ninv\n"),
]

for name, feed in DEMOS:
    print("\n" + "#" * 16 + f" DEMO: {name} " + "#" * 16)
    sys.stdin = io.StringIO(feed)
    matrix_tool.main()
