
from database import get_connection


def seed_exercises():
    exercises = [
        (
            "Push-ups", 1, "Chest", "None",
            "Lower your body and push back up.",
            "Beginner"
        ),
        (
            "Bench Press", 1, "Chest", "Barbell",
            "Press the barbell upward from your chest.",
            "Intermediate"
        ),
        (
            "Squats", 1, "Legs", "None",
            "Bend your knees and lower your hips.",
            "Beginner"
        ),
        (
            "Running", 2, "Full Body", "Treadmill",
            "Run at a comfortable and steady pace.",
            "Beginner"
        ),
        (
            "Jumping Jacks", 2, "Full Body", "None",
            "Jump while spreading your arms and legs.",
            "Beginner"
        ),
        (
            "Plank", 4, "Core", "None",
            "Hold your body straight using your forearms and toes.",
            "Beginner"
        ),
        (
            "Crunches", 4, "Abdominals", "None",
            "Lift your shoulders slightly while lying on your back.",
            "Beginner"
        ),
        (
            "Yoga Stretch", 3, "Full Body", "Yoga Mat",
            "Perform gentle stretching movements.",
            "Beginner"
        ),
        (
            "Single Leg Stand", 5, "Legs", "None",
            "Stand on one leg while maintaining balance.",
            "Beginner"
        )
    ]

    connection = get_connection()

    if connection is None:
        print("Unable to connect to database.")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO exercises
            (
                exercise_name,
                category_id,
                muscle_group,
                equipment,
                instructions,
                difficulty_level
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.executemany(query, exercises)
        connection.commit()

        print(f"{cursor.rowcount} exercises inserted successfully!")

    except Exception as error:
        connection.rollback()
        print(f"Error inserting exercises: {error}")

    finally:
        if cursor:
            cursor.close()
        connection.close()


if __name__ == "__main__":
    seed_exercises()
