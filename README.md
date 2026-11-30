# GITutor Lesson 4 (Debugging): Fix Unreachable Elif Branch Order

## Task
Fix `src/grade_band.py` where checking `score >= 60` before `score >= 90` prevents top scores from ever returning `"A"`.
Expected bands:
- `>= 90` -> `"A"`
- `>= 75` -> `"B"`
- `>= 60` -> `"C"`
- `< 60` -> `"F"`

## Run Tests Locally
```bash
python -m pip install pytest
python -m pytest -q
```
