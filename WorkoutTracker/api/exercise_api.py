
import requests

BASE_URL = "https://wger.de/api/v2/exerciseinfo/"


def fetch_exercises(limit=10):
    try:
        response = requests.get(
            BASE_URL,
            params={"limit": limit},
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        exercises = []

        for item in data["results"]:

            english_translation = None

            for translation in item["translations"]:
                if translation["language"] == 2:
                    english_translation = translation
                    break

            if english_translation:
                exercises.append({
                    "name": english_translation["name"],
                    "description": english_translation["description_source"],
                    "category": item["category"]["name"],
                    "equipment": [
                        equipment["name"]
                        for equipment in item["equipment"]
                    ]
                })

        print("API connection successful!")
        print("English exercises found:", len(exercises))

        return exercises

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return []

    except (ValueError, KeyError, TypeError) as error:
        print("Unable to process API response:", error)
        return []


if __name__ == "__main__":
    exercises = fetch_exercises()

    print("\n========== ENGLISH EXERCISES ==========")

    for exercise in exercises:
        print(exercise)
