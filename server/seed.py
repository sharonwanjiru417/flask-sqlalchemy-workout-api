from datetime import date

from app import app
from models import *

with app.app_context():
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    pushups = Exercise(name="Push-ups", category="Strength", equipment_needed=False)
    squats = Exercise(name="Squats", category="Strength", equipment_needed=False)
    plank = Exercise(name="Plank", category="Core", equipment_needed=False)
    bench_press = Exercise(name="Bench Press", category="Strength", equipment_needed=True)

    upper_body = Workout(date=date(2026, 12, 1), duration_minutes=45, notes="Upper body day")
    leg_day = Workout(date=date(2026, 12, 2), duration_minutes=50, notes="Leg day")
    core_day = Workout(date=date(2026, 12, 3), duration_minutes=30, notes="Core day")

    links= [
        WorkoutExercise(workout=upper_body, exercise=pushups, reps=15, sets=3),
        WorkoutExercise(workout=upper_body, exercise=bench_press, reps=10, sets=4),
        WorkoutExercise(workout=leg_day, exercise=squats, reps=20, sets=3),
        WorkoutExercise(workout=core_day, exercise=plank, duration_seconds=60),
        WorkoutExercise(workout=core_day, exercise=pushups, reps=10, sets=2)
    ]
    

    db.session.add_all([pushups, squats, plank, bench_press])
    db.session.add_all([upper_body, leg_day, core_day])
    db.session.add_all(links)
    db.session.commit()

    print ("Database seeded successfully!")
         
                        