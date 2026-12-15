import pytest

from wemake_python_styleguide.logic.tree.exceptions import traverse_exception


class _MyCustomError(ValueError):
    """Class for test."""


class _WrongClassError(NameError):
    """Class for test."""


@pytest.mark.parametrize('class_cls', [_MyCustomError, _WrongClassError])
def test_ignores_custom_exception(class_cls):
    """Check that custom exception not in built-in exceptions hierarchy."""
    exceptions = traverse_exception(BaseException)

    assert class_cls.__name__ not in exceptions
