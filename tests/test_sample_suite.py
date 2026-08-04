import os


def test_addition_works():
    assert 2 + 2 == 4


def test_string_contains():
    assert "automation" in "test automation"


def test_optional_demo_failure():
    """Set DEMO_FAIL=1 to practice failure analysis in CI/reporting."""
    if os.getenv("DEMO_FAIL") == "1":
        assert False, "intentional demo failure for reporting practice"
    assert True
