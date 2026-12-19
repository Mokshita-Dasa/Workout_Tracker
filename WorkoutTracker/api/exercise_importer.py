
from api.exercise_api import fetch_exercises
from database import get_connection


# Map API categories to our existing database categories
CATEGORY_MAPPING = {
    "Abs": "Core",
    "Legs": "Strength Training",
    "Arms": "Strength Training",
    "Shoulders": "Strength Training",
    "Chest": "Strength Training",
    "Back": "Strength Training",
    "Cardio": "Cardio",
    "Stretching": "Flexibility",
    "Balance": "Balance"
}


def import_exercises():

    exercises = fetch_exercises()

    if not exercises:
        print("No exercises available to import.")
        return

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    imported = 0
    skipped = 0

    try:
        for exercise in exercises:

            name = exercise["name"]
            api_category = exercise["category"]

            # Find matching database category
            category_name = CATEGORY_MAPPING.get(api_category)

            if category_name is None:
                print(f"Skipped: {name} (Unknown category)")
                skipped += 1
                continue

            cursor.execute(
                "SELECT category_id FROM categories WHERE category_name = %s",
                (category_name,)
            )

            result = cursor.fetchone()

            if result is None:
                print(f"Skipped: {name} (Database category not found)")
                skipped += 1
                continue

            category_id = result[0]

            # Avoid importing duplicate exercises
            cursor.execute(
                "SELECT exercise_id FROM exercises WHERE exercise_name = %s",
                (name,)
            )

            if cursor.fetchone():
                print(f"Already exists: {name}")
                skipped += 1
                continue

            equipment = ", ".join(exercise["equipment"])

            cursor.execute(
                """
                INSERT INTO exercises
                (exercise_name, category_id, muscle_group,
                 equipment, instructions, difficulty_level)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    name,
                    category_id,
                    api_category,
                    equipment,
                    exercise["description"],
                    "Beginner"
                )
            )

            imported += 1
            print(f"Imported: {name}")

        connection.commit()

        print("\n========== IMPORT SUMMARY ==========")
        print("Successfully imported:", imported)
        print("Skipped:", skipped)

    except Exception as error:
        connection.rollback()
        print("Import failed:", error)

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    import_exercises()
