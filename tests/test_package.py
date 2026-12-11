"""Checks that the bill_calculator package is installed and can be imported."""


def test_package_imports():
    # The import sits inside the test so that a failure shows up as a failed
    # test with a clear message, not as an error while pytest collects tests.
    import bill_calculator

    assert bill_calculator.__name__ == "bill_calculator"
