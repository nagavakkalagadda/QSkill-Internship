"""Slab 1 - Task 3: Matrix Operations Tool (interactive CLI, NumPy-backed).

Run:
    python matrix_tool.py

Enter matrices row by row, space-separated, then pick an operation:
addition, subtraction, multiplication (matrix), element-wise product,
transpose, determinant, or inverse.
"""
import numpy as np

OPERATIONS = {
    "add": "Addition (A + B)",
    "sub": "Subtraction (A - B)",
    "mul": "Matrix Multiplication (A @ B)",
    "elem": "Element-wise Product (A * B)",
    "trans": "Transpose",
    "det": "Determinant",
    "inv": "Inverse",
}


def print_matrix(title, m):
    print(f"\n{title}")
    print(np.array2string(m, precision=3, suppress_small=True))


def prompt_matrix(name):
    print(f"\nEnter dimensions for {name} (rows columns):")
    while True:
        dims = input(f"  {name} dimensions (e.g. 3 3): ").split()
        if len(dims) == 2:
            r, c = int(dims[0]), int(dims[1])
            if 0 < r < 20 and 0 < c < 20:
                break
            print("  Rows/columns must be between 1 and 19.")
        else:
            print("  Please enter exactly two numbers.")
    print(f"  Now enter {r} row(s), {c} value(s) each, space-separated:")
    rows = []
    for i in range(r):
        while True:
            vals = [float(x) for x in input(f"    row {i+1}: ").split()]
            if len(vals) == c:
                break
            print(f"    Expected {c} values, got {len(vals)}. Try again.")
        rows.append(vals)
    return np.array(rows)


def main():
    print("=" * 52)
    print("       MATRIX OPERATIONS TOOL  (NumPy)")
    print("=" * 52)
    A = prompt_matrix("Matrix A")
    print_matrix("Matrix A", A)

    print("\nSingle-matrix operations (Transpose / Determinant / Inverse) apply to A. Choose one:")
    for k, label in OPERATIONS.items():
        print(f"  {k:>5}  {label}")
    op = input("Operation code: ").strip().lower()
    if op not in OPERATIONS:
        print("Unknown operation.")
        return

    if op in ("trans", "det", "inv"):
        if op == "trans":
            print_matrix("A^T =\n", A.T)
        elif op == "det":
            if A.shape[0] != A.shape[1]:
                print("Determinant is only defined for square matrices.")
            else:
                print(f"\nDet(A) = {np.linalg.det(A):.6f}")
        else:
            if A.shape[0] != A.shape[1]:
                print("Inverse is only defined for square matrices.")
            elif abs(np.linalg.det(A)) < 1e-12:
                print("Matrix is singular (determinant = 0), no inverse exists.")
            else:
                print_matrix("A^-1 =\n", np.linalg.inv(A))
        return

    B = prompt_matrix("Matrix B")
    print_matrix("Matrix B", B)

    if op == "add":
        if A.shape != B.shape:
            print("Cannot add: matrices must have the same dimensions.")
        else:
            print_matrix("A + B =\n", A + B)
    elif op == "sub":
        if A.shape != B.shape:
            print("Cannot subtract: matrices must have the same dimensions.")
        else:
            print_matrix("A - B =\n", A - B)
    elif op == "mul":
        if A.shape[1] != B.shape[0]:
            print(f"Cannot multiply: A has {A.shape[1]} columns, B has {B.shape[0]} rows.")
        else:
            print_matrix("A @ B =\n", A @ B)
    else:  # elem
        if A.shape != B.shape:
            print("Element-wise product needs the same dimensions.")
        else:
            print_matrix("A * B (element-wise) =\n", A * B)


if __name__ == "__main__":
    main()
