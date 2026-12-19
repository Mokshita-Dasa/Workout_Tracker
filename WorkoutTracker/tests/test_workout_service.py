
from services.workout_service import WorkoutService


def test_view_workout_history():
    result = WorkoutService.view_workout_history()
    assert result is None


def test_daily_summary():
    result = WorkoutService.daily_summary()
    assert result is None


def test_weekly_progress():
    result = WorkoutService.weekly_progress()
    assert result is None
