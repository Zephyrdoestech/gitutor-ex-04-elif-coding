# GITutor Lesson 4 (Coding): Classify Mastery Tier

## Task
Open `src/mastery.py` and implement `classify_mastery(percent, has_passed_debug)` returning:
- `"MASTERED"` when `percent >= 90` and `has_passed_debug` is `True`
- `"PROFICIENT"` when `percent >= 75`
- `"DEVELOPING"` when `percent >= 50`
- `"STARTER"` otherwise

## Run Tests Locally
```bash
python -m pip install pytest
python -m pytest -q
```
