
from database import get_connection


class ExerciseService:

    @staticmethod
    def view_all_exercises():
        connection = get_connection()

        if connection is None:
            print("Unable to connect to database.")
            return

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    e.exercise_id,
                    e.exercise_name,
                    c.category_name,
                    e.muscle_group,
                    e.equipment,
                    e.difficulty_level
                FROM exercises e
                JOIN categories c
                    ON e.category_id = c.category_id
                ORDER BY e.exercise_id
            """

            cursor.execute(query)
            exercises = cursor.fetchall()

            if not exercises:
                print("No exercises found.")
                return

            print("\n========== EXERCISE LIST ==========")

            for exercise in exercises:
                print(f"\nID: {exercise['exercise_id']}")
                print(f"Name: {exercise['exercise_name']}")
                print(f"Category: {exercise['category_name']}")
                print(f"Muscle Group: {exercise['muscle_group']}")
                print(f"Equipment: {exercise['equipment']}")
                print(f"Difficulty: {exercise['difficulty_level']}")
                print("-----------------------------------")

        except Exception as error:
            print(f"Error retrieving exercises: {error}")

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def search_exercise(search_name):
        connection = get_connection()

        if connection is None:
            print("Unable to connect to database.")
            return

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    e.exercise_id,
                    e.exercise_name,
                    c.category_name,
                    e.muscle_group,
                    e.equipment,
                    e.difficulty_level
                FROM exercises e
                JOIN categories c
                    ON e.category_id = c.category_id
                WHERE e.exercise_name LIKE %s
            """

            cursor.execute(query, (f"%{search_name}%",))
            exercises = cursor.fetchall()

            if not exercises:
                print("No matching exercises found.")
                return

            print("\n========== SEARCH RESULTS ==========")

            for exercise in exercises:
                print(f"ID: {exercise['exercise_id']}")
                print(f"Name: {exercise['exercise_name']}")
                print(f"Category: {exercise['category_name']}")
                print(f"Muscle Group: {exercise['muscle_group']}")
                print(f"Equipment: {exercise['equipment']}")
                print(f"Difficulty: {exercise['difficulty_level']}")
                print("-----------------------------------")

        except Exception as error:
            print(f"Error searching exercises: {error}")

        finally:
            if cursor:
                cursor.close()
            connection.close()


    @staticmethod
    def add_exercise(name, category_id, muscle_group, equipment,
                     instructions, difficulty):

        connection = get_connection()

        if connection is None:
            print("Unable to connect to database.")
            return

        cursor = None

        try:
            if not name.strip():
                print("Exercise name cannot be empty.")
                return

            if difficulty not in ("Beginner", "Intermediate", "Advanced"):
                print("Invalid difficulty level.")
                return

            if category_id <= 0:
                print("Invalid category ID.")
                return

            cursor = connection.cursor()

            query = """
                INSERT INTO exercises
                (exercise_name, category_id, muscle_group,
                 equipment, instructions, difficulty_level)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                name, category_id, muscle_group,
                equipment, instructions, difficulty
            )

            cursor.execute(query, values)
            connection.commit()

            print("Exercise added successfully!")
            print("New Exercise ID:", cursor.lastrowid)

        except Exception as error:
            connection.rollback()
            print(f"Error adding exercise: {error}")

        finally:
            if cursor:
                cursor.close()
            connection.close()
