from src.mastery import classify_mastery


def test_mastered_requires_debug():
    assert classify_mastery(95, True) == "MASTERED"
    assert classify_mastery(95, False) == "PROFICIENT"


def test_proficient_tier():
    assert classify_mastery(75, False) == "PROFICIENT"
    assert classify_mastery(60, True) == "DEVELOPING"


def test_starter_tier():
    assert classify_mastery(49, True) == "STARTER"
