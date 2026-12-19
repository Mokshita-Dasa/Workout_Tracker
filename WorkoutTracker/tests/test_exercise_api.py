
from api.exercise_api import fetch_exercises


def test_fetch_exercises():
    exercises = fetch_exercises(limit=5)

    assert isinstance(exercises, list)


def test_exercise_data_structure():
    exercises = fetch_exercises(limit=5)

    if exercises:
        exercise = exercises[0]

        assert "name" in exercise
        assert "description" in exercise
        assert "category" in exercise
        assert "equipment" in exercise
