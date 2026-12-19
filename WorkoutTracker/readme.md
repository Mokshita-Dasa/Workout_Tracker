# Workout Tracker

A Python-based Workout Tracker application that helps users manage exercises, record workout sessions, and monitor their fitness progress using MySQL.

## Project Overview

Workout Tracker is a console-based application developed using Python and MySQL. It allows users to manage exercise information, create workout sessions, record exercise details, and track daily and weekly workout progress.

The application also integrates the **wger REST API** to fetch exercise information and import it into the local database.

## Features

### 1. Exercise Management
- View all available exercises.
- Search exercises by name.
- Add new exercises.
- Organize exercises into different categories.

### 2. Workout Management
- Start a new workout session.
- Add exercises to an active workout.
- Record sets, repetitions, weight, and duration.
- Add notes to workout sessions.
- Complete workout sessions.
- Calculate workout duration automatically.

### 3. Workout Tracking
- View workout history.
- View details of individual workouts.
- Generate daily workout summaries.
- Track weekly workout progress.

### 4. REST API Integration
- Fetch exercise information from the wger API.
- Retrieve exercise names, descriptions, categories, and equipment.
- Import API exercise data into MySQL.
- Skip duplicate exercise names during import.

### 5. Automated Testing
- Database connection testing.
- Exercise API testing.
- Exercise service testing.
- Workout service testing using Pytest.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| MySQL | Database management |
| MySQL Connector | Database connectivity |
| REST API | External exercise data |
| wger API | Exercise information |
| Requests | HTTP API communication |
| Pytest | Automated testing |
| python-dotenv | Environment variable management |
| VS Code | Development environment |

## Project Structure

WorkoutTracker/
│
├── api/
│   ├── __init__.py
│   ├── exercise_api.py
│   └── exercise_importer.py
│
├── services/
│   ├── exercise_service.py
│   └── workout_service.py
│
├── seeders/
│
├── tests/
│   ├── test_database.py
│   ├── test_exercise_api.py
│   ├── test_exercise_service.py
│   └── test_workout_service.py
│
├── main.py
├── database.py
├── config.py
├── requirements.txt
├── .env
└── .gitignore

## Database Design

Database Name: `workout_tracker_db`

The application uses four main tables:

### 1. categories
Stores exercise categories such as:
- Strength Training
- Cardio
- Flexibility
- Core
- Balance

### 2. exercises
Stores exercise information, including:
- Exercise name
- Category ID
- Muscle group
- Equipment
- Instructions
- Difficulty level

### 3. workouts
Stores workout session information, including:
- Workout date
- Start time
- End time
- Duration
- Notes
- Workout status

### 4. workout_details
Stores individual exercise details associated with workout sessions, including:
- Workout ID
- Exercise ID
- Sets
- Repetitions
- Weight
- Duration
- Notes

## Installation and Setup

### Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL


Replace the URL with your actual GitHub repository URL.

### Step 2: Navigate to the Project Folder

cd WorkoutTracker

### Step 3: Create a Virtual Environment

python -m venv venv

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

.\venv\Scripts\Activate.ps1

### Step 5: Install Dependencies

pip install -r requirements.txt


### Step 6: Create the MySQL Database

Open MySQL Workbench and execute:

CREATE DATABASE workout_tracker_db;


Create the required tables and foreign-key relationships using the project's database schema.

### Step 7: Configure Environment Variables

Create a `.env` file in the project root directory:

DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=workout_tracker_db


Replace `your_mysql_password` with your local MySQL password.

**Important:** Never upload your `.env` file or database password to GitHub.

### Step 8: Run the Application

python main.py

## Running Automated Tests

Run the following command from the project root directory:

python -m pytest -v

### Test Results

The project currently has 8 automated tests, and all 8 tests passed successfully.

## API Integration

This project uses the public wger exercise API:

https://wger.de/api/v2/exerciseinfo/

The API provides exercise information that is processed and imported into the local MySQL database.

## Current Project Statistics

| Component | Total |
|---|---:|
| Exercise Categories | 5 |
| Exercises | 21 |
| Workout Sessions | 2 |
| Workout Exercise Entries | 2 |
| Completed Workouts | 2 |
| Automated Tests Passed | 8 |

## Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and object-oriented programming.
- MySQL database design and management.
- CRUD operations and SQL queries.
- Python and MySQL integration.
- REST API integration and JSON processing.
- Error handling and input validation.
- Environment variable management.
- Automated testing using Pytest.
- Modular project development.

## Future Enhancements

- Develop a web-based frontend.
- Add user registration and login.
- Display workout progress using charts.
- Add advanced workout analytics.
- Improve automated test coverage.

## Author

**Mokshita Dasa**

## License

This project is developed for educational and portfolio purposes."# Workout_Tracker" 
