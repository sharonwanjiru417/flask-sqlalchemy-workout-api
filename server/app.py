from flask import Flask, jsonify, request
from flask_migrate import Migrate

from models import *

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)
db.init_app(app)

@app.route('/workouts', methods=['GET'])
def get_workouts():
    return jsonify([])

@app.route('/workouts/<int:workout_id>', methods=['GET'])
def get_workout(workout_id):
    return jsonify({})

@app.route('/workouts', methods=['POST'])
def create_workout():
    return jsonify({}), 201

@app.route('/workouts/<int:workout_id>', methods=['DELETE'])
def delete_workout(workout_id):
    return '', 204

@app.route('/exercises', methods=['GET'])
def get_exercises():
    return jsonify([])

@app.route('/exercises/<int:exercise_id>', methods=['GET'])
def get_exercise(exercise_id):
    return jsonify({})
                   
if __name__ == '__main__':
    app.run(port=5555, debug=True)