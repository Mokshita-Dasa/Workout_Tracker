
from services.exercise_service import ExerciseService
from services.workout_service import WorkoutService


def main():

    while True:

        print("\n========== WORKOUT TRACKER ==========")
        print("1. View All Exercises")
        print("2. Search Exercise")
        print("3. Add New Exercise")
        print("4. Import Exercises from API")
        print("5. Start New Workout")
        print("6. Add Exercise to Workout")
        print("7. Complete Workout")
        print("8. View Workout History")
        print("9. View Daily Summary")
        print("10. View Weekly Progress")
        print("11. View Workout details")
        print("12. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            ExerciseService.view_all_exercises()

        elif choice == "2":
            name = input("Enter exercise name to search: ")
            ExerciseService.search_exercise(name)

        
        elif choice == "3":
            print("\n========== ADD NEW EXERCISE ==========")

            name = input("Enter exercise name: ")

            print("\nAvailable Categories:")
            print("1. Strength Training")
            print("2. Cardio")
            print("3. Flexibility")
            print("4. Core")
            print("5. Balance")

            try:
                category_id = int(input("Enter category ID: "))

                muscle_group = input("Enter muscle group: ")
                equipment = input("Enter equipment (or press Enter for None): ")
                instructions = input("Enter exercise instructions: ")

                print("\nDifficulty Levels:")
                print("1. Beginner")
                print("2. Intermediate")
                print("3. Advanced")

                difficulty_choice = input("Choose difficulty: ")

                difficulty_levels = {
                    "1": "Beginner",
                    "2": "Intermediate",
                    "3": "Advanced"
                }

                difficulty = difficulty_levels.get(difficulty_choice)

                if difficulty is None:
                    print("Invalid difficulty selection.")

                else:
                    ExerciseService.add_exercise(
                        name,
                        category_id,
                        muscle_group,
                        equipment or None,
                        instructions,
                        difficulty
                    )

            except ValueError:
                print("Please enter a valid category ID.")

        elif choice == "4":
            from api.exercise_importer import import_exercises
            import_exercises()

        elif choice == "5":
            notes = input("Enter workout notes: ")
            WorkoutService.start_workout(notes)


        elif choice == "6":
            print("\n========== ADD EXERCISE TO WORKOUT ==========")

            try:
                workout_id = int(input("Enter workout ID: "))
                exercise_id = int(input("Enter exercise ID: "))
                sets = int(input("Enter number of sets: "))
                repetitions = int(input("Enter repetitions: "))

                weight_kg = float(input("Enter weight in kg (0 if none): "))
                duration_seconds = int(input("Enter duration in seconds (0 if none): "))

                notes = input("Enter notes: ")

                WorkoutService.add_exercise_to_workout(
                    workout_id,
                    exercise_id,
                    sets,
                    repetitions,
                    weight_kg,
                    duration_seconds,
                    notes
                )

            except ValueError:
                print("Please enter valid numeric values.")


        elif choice == "7":
            workout_id = int(input("Enter workout ID: "))
            WorkoutService.complete_workout(workout_id)

        elif choice == "8":
            WorkoutService.view_workout_history()

        elif choice == "9":
            WorkoutService.daily_summary()

        elif choice == "10":
            WorkoutService.weekly_progress()

        elif choice == "11":
            workout_id = int(input("Enter workout ID: "))
            WorkoutService.view_workout_details(workout_id)

        elif choice == "12":
            print("Thank you for using Workout Tracker!")
            break

        else:
            print("Invalid choice. Please enter 1-11.")


if __name__ == "__main__":
    main()
