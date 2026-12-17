"""Smoke tests verifying the local Python ML environment and Day 1 starter code."""

import numpy as np
import torch

from foundations.week01_day01_numpy_basics import matmul_pure_python


def test_matmul_matches_numpy() -> None:
    a = [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]
    b = [[7.0, 8.0], [9.0, 10.0], [11.0, 12.0]]
    expected = np.array(a) @ np.array(b)
    actual = np.array(matmul_pure_python(a, b))
    assert np.allclose(actual, expected)


def test_torch_autograd_basic() -> None:
    x = torch.tensor(3.0, requires_grad=True)
    y = x**2 + 2 * x + 1
    y.backward()
    assert x.grad is not None
    assert float(x.grad.item()) == 8.0
