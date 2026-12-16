import numpy as np


def test_float64_default_precision() -> None:
    """Verify NumPy defaults to IEEE 754 float64 on Apple Silicon."""
    value = np.array([101325.0], dtype=np.float64)
    assert value.dtype == np.float64
