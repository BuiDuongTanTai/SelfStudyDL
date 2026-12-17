"""Week 1 - Day 1 Starter: NumPy & Basic Matrix Operations.

Chạy thử vào sáng Thứ Hai (21/12/2026) để kiểm tra môi trường và thực hành
phép nhân ma trận cơ bản (so sánh vòng lặp Python thuần với NumPy).
"""

from __future__ import annotations

import numpy as np


def matmul_pure_python(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    """Nhân hai ma trận 2D bằng Python thuần."""
    rows_a, cols_a = len(a), len(a[0])
    rows_b, cols_b = len(b), len(b[0])
    if cols_a != rows_b:
        raise ValueError(f"Incompatible shapes: ({rows_a}, {cols_a}) vs ({rows_b}, {cols_b})")

    result = [[0.0 for _ in range(cols_b)] for _ in range(rows_a)]
    for i in range(rows_a):
        for k in range(cols_a):
            aik = a[i][k]
            for j in range(cols_b):
                result[i][j] += aik * b[k][j]
    return result


def main() -> None:
    a = [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]
    b = [[7.0, 8.0], [9.0, 10.0], [11.0, 12.0]]

    py_out = np.array(matmul_pure_python(a, b))
    np_out = np.array(a) @ np.array(b)

    assert np.allclose(py_out, np_out), "Pure Python matmul does not match NumPy!"
    print("Day 1 NumPy & Matrix check PASSED!")
    print("Result:\n", np_out)


if __name__ == "__main__":
    main()
