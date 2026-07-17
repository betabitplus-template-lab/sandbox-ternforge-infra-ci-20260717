from ternforge_ci_smoke import answer


def test_answer() -> None:
    assert answer() == 42
