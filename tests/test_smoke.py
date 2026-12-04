import sys

import numpy as np

from ai_math_foundations import __version__


def test_package_version() -> None:
    """Verify the package imports cleanly and exposes its semantic version."""
    assert __version__ == "0.1.0"


def test_python_version_supported() -> None:
    """Ensure the runtime meets the minimum supported Python version."""
    assert sys.version_info >= (3, 12)


def test_numpy_available() -> None:
    """Verify NumPy array operations run cleanly in the project environment."""
    a = np.array([1.0, 2.0, 3.0])
    b = np.array([4.0, 5.0, 6.0])
    assert np.isclose(float(np.dot(a, b)), 32.0)
