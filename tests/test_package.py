import curly_fortnight


def test_package_is_importable() -> None:
    assert curly_fortnight.__version__ == "0.1.0"


def test_public_api_is_declared() -> None:
    assert "__version__" in curly_fortnight.__all__
