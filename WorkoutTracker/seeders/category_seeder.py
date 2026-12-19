
from database import get_connection


def seed_categories():
    categories = [
        ("Strength Training", "Exercises that build muscle strength."),
        ("Cardio", "Exercises that improve cardiovascular fitness."),
        ("Flexibility", "Exercises that improve flexibility."),
        ("Core", "Exercises that strengthen abdominal and core muscles."),
        ("Balance", "Exercises that improve body balance and stability.")
    ]

    connection = get_connection()

    if connection is None:
        print("Unable to connect to database.")
        return

    try:
        cursor = connection.cursor()

        query = """
            INSERT IGNORE INTO categories
            (category_name, description)
            VALUES (%s, %s)
        """

        cursor.executemany(query, categories)
        connection.commit()

        print("Categories inserted successfully!")

    except Exception as error:
        connection.rollback()
        print(f"Error inserting categories: {error}")

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    seed_categories()
