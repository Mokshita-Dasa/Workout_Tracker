
from services.exercise_service import ExerciseService


def test_view_all_exercises():
    result = ExerciseService.view_all_exercises()
    assert result is None


def test_search_exercise():
    result = ExerciseService.search_exercise("Push-ups")
    assert result is None
