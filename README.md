# flask-sqlalchemy-workout-api

A backend API for personal trainers to track workouts and the exercises inside them.
Built with Flask, SQLAlchemy and Marshmallow

## Installation
1.Clone the repository and enter it:

git clone https://github.com/sharonwanjiru417/flask-sqlalchemy-workout-api.git
cd flask-sqlalchemy-workout-api

2.Install dependencies and open the virtual environment

pipenv install
pipenv shell

3.Set up the databases and add sample data
cd server
flask db upgrade head
python seed.py

## Running the app

cd server
python app.py

The API runs at http://localhost:5555

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | /workouts | List all workouts |
| GET | /workouts/<id> | Show one workout with its exercises, including reps, sets and duration |
| POST | /workouts | Create a workout (date, duration_minutes, notes) |
| DELETE | /workouts/<id> | Delete a workout and its workout_exercises |
| GET | /exercises | List all exercises |
| GET | /exercises/<id> | Show one exercise and the workouts it appears in |
| POST | /exercises | Create an exercise (name, category, equipment_needed) |
| DELETE | /exercises/<id> | Delete an exercise and its workout_exercises |
| POST | /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises | Add an exercise to a workout with reps, sets or duration_seconds |

## Validations
- Table constraints: unique exercise names, positive duration, reps, sets and seconds
- Model validations: non-empty exercise text, positive numbers
- Schema validations: field lengths, number ranges, and reps and sets or a duration must be provided