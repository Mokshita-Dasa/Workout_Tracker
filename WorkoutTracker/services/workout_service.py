
from database import get_connection
from datetime import datetime


class WorkoutService:

    @staticmethod
    def start_workout(notes=""):
        connection = get_connection()

        if connection is None:
            print("Unable to connect to database.")
            return

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO workouts
                (workout_date, start_time, notes, status)
                VALUES (%s, %s, %s, %s)
            """

            current_time = datetime.now()

            values = (
                current_time.date(),
                current_time,
                notes,
                "In Progress"
            )

            cursor.execute(query, values)
            connection.commit()

            workout_id = cursor.lastrowid

            print("\nWorkout started successfully!")
            print("Workout ID:", workout_id)
            print("Start Time:", current_time.strftime("%Y-%m-%d %H:%M:%S"))

            return workout_id

        except Exception as error:
            connection.rollback()
            print(f"Error starting workout: {error}")
            return None

        finally:
            if cursor:
                cursor.close()
            connection.close()


    @staticmethod
    def add_exercise_to_workout(
        workout_id,
        exercise_id,
        sets,
        repetitions,
        weight_kg=0,
        duration_seconds=0,
        notes=""
    ):
        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:
            # Validate input values
            if workout_id <= 0 or exercise_id <= 0:
                raise ValueError("Workout ID and Exercise ID must be positive.")

            if sets <= 0 or repetitions <= 0:
                raise ValueError("Sets and repetitions must be positive.")

            if weight_kg < 0 or duration_seconds < 0:
                raise ValueError("Weight and duration cannot be negative.")

            # Check whether workout exists and is in progress
            cursor.execute(
                """
                SELECT status
                FROM workouts
                WHERE workout_id = %s
                """,
                (workout_id,)
            )

            workout = cursor.fetchone()

            if workout is None:
                print("Workout not found.")
                return

            if workout[0] != "In Progress":
                print("Cannot add exercises. Workout is not in progress.")
                return

            # Check whether exercise exists
            cursor.execute(
                """
                SELECT exercise_id
                FROM exercises
                WHERE exercise_id = %s
                """,
                (exercise_id,)
            )

            exercise = cursor.fetchone()

            if exercise is None:
                print("Exercise not found.")
                return

            # Insert workout exercise details
            cursor.execute(
                """
                INSERT INTO workout_details
                (workout_id, exercise_id, sets, repetitions,
                weight_kg, duration_seconds, notes)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    workout_id,
                    exercise_id,
                    sets,
                    repetitions,
                    weight_kg,
                    duration_seconds,
                    notes
                )
            )

            connection.commit()

            print("Exercise added to workout successfully!")

        except ValueError as error:
            print("Invalid input:", error)

        except Exception as error:
            connection.rollback()
            print("Error adding exercise to workout:", error)

        finally:
            cursor.close()
            connection.close()


    @staticmethod
    def complete_workout(workout_id):
        connection = get_connection()

        if connection is None:
            print("Unable to connect to database.")
            return

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT start_time, status
                FROM workouts
                WHERE workout_id = %s
            """

            cursor.execute(query, (workout_id,))
            workout = cursor.fetchone()

            if workout is None:
                print("Workout not found.")
                return

            if workout[1] != "In Progress":
                print("Workout is not in progress.")
                return

            end_time = datetime.now()
            start_time = workout[0]

            duration = int((end_time - start_time).total_seconds() // 60)

            update_query = """
                UPDATE workouts
                SET end_time = %s,
                    duration_minutes = %s,
                    status = 'Completed'
                WHERE workout_id = %s
            """

            cursor.execute(
                update_query,
                (end_time, duration, workout_id)
            )

            connection.commit()

            print("\nWorkout completed successfully!")
            print("Workout ID:", workout_id)
            print("Duration:", duration, "minutes")
            print("Status: Completed")

        except Exception as error:
            connection.rollback()
            print(f"Error completing workout: {error}")

        finally:
            if cursor:
                cursor.close()
            connection.close()


    @staticmethod
    def view_workout_history():
        connection = get_connection()

        if connection is None:
            print("Unable to connect to database.")
            return

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    workout_id,
                    workout_date,
                    start_time,
                    end_time,
                    duration_minutes,
                    notes,
                    status
                FROM workouts
                ORDER BY workout_date DESC, workout_id DESC
            """

            cursor.execute(query)
            workouts = cursor.fetchall()

            if not workouts:
                print("No workout history found.")
                return

            print("\n========== WORKOUT HISTORY ==========")

            for workout in workouts:
                print(f"\nWorkout ID: {workout['workout_id']}")
                print(f"Date: {workout['workout_date']}")
                print(f"Start Time: {workout['start_time']}")
                print(f"End Time: {workout['end_time']}")
                print(f"Duration: {workout['duration_minutes']} minutes")
                print(f"Notes: {workout['notes']}")
                print(f"Status: {workout['status']}")
                print("-------------------------------------")

        except Exception as error:
            print(f"Error retrieving workout history: {error}")

        finally:
            if cursor:
                cursor.close()
            connection.close()



    @staticmethod
    def view_workout_details(workout_id):

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT
                    w.workout_id,
                    w.workout_date,
                    w.status,
                    e.exercise_name,
                    wd.sets,
                    wd.repetitions,
                    wd.weight_kg,
                    wd.duration_seconds,
                    wd.notes
                FROM workouts w
                JOIN workout_details wd
                    ON w.workout_id = wd.workout_id
                JOIN exercises e
                    ON wd.exercise_id = e.exercise_id
                WHERE w.workout_id = %s
                """,
                (workout_id,)
            )

            records = cursor.fetchall()

            if not records:
                print("No workout details found.")
                return

            print("\n========== WORKOUT DETAILS ==========")
            print("Workout ID:", records[0][0])
            print("Date:", records[0][1])
            print("Status:", records[0][2])

            for record in records:
                print("\n----------------------------")
                print("Exercise:", record[3])
                print("Sets:", record[4])
                print("Repetitions:", record[5])
                print("Weight:", record[6], "kg")
                print("Duration:", record[7], "seconds")
                print("Notes:", record[8])

        except Exception as error:
            print("Error viewing workout details:", error)

        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def daily_summary():
        connection = get_connection()

        if connection is None:
            print("Unable to connect to database.")
            return

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    COUNT(DISTINCT w.workout_id) AS total_workouts,
                    COALESCE(SUM(w.duration_minutes), 0) AS total_minutes,
                    COUNT(wd.detail_id) AS total_exercises,
                    COALESCE(SUM(wd.sets), 0) AS total_sets
                FROM workouts w
                LEFT JOIN workout_details wd
                    ON w.workout_id = wd.workout_id
                WHERE w.workout_date = CURDATE()
                  AND w.status = 'Completed'
            """

            cursor.execute(query)
            summary = cursor.fetchone()

            print("\n========== DAILY WORKOUT SUMMARY ==========")
            print("Date:", datetime.now().date())
            print("Completed Workouts:", summary["total_workouts"])
            print("Total Duration:", summary["total_minutes"], "minutes")
            print("Exercises Performed:", summary["total_exercises"])
            print("Total Sets:", summary["total_sets"])
            print("============================================")

        except Exception as error:
            print(f"Error generating daily summary: {error}")

        finally:
            if cursor:
                cursor.close()
            connection.close()


    @staticmethod
    def weekly_progress():
        connection = get_connection()

        if connection is None:
            print("Unable to connect to database.")
            return

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    COUNT(DISTINCT w.workout_id) AS total_workouts,
                    COALESCE(SUM(w.duration_minutes), 0) AS total_minutes,
                    COUNT(wd.detail_id) AS total_exercises,
                    COALESCE(SUM(wd.sets), 0) AS total_sets
                FROM workouts w
                LEFT JOIN workout_details wd
                    ON w.workout_id = wd.workout_id
                WHERE YEARWEEK(w.workout_date, 1) = YEARWEEK(CURDATE(), 1)
                  AND w.status = 'Completed'
            """

            cursor.execute(query)
            progress = cursor.fetchone()

            print("\n========== WEEKLY WORKOUT PROGRESS ==========")
            print("Week: Monday to Sunday")
            print("Completed Workouts:", progress["total_workouts"])
            print("Total Duration:", progress["total_minutes"], "minutes")
            print("Exercises Performed:", progress["total_exercises"])
            print("Total Sets:", progress["total_sets"])
            print("==============================================")

        except Exception as error:
            print(f"Error generating weekly progress: {error}")

        finally:
            if cursor:
                cursor.close()
            connection.close()



