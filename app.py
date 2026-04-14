from flask import Flask, request, jsonify
from database import db
from datetime import datetime
from models.Meal import Meal

app = Flask(__name__)

app.config["SECRET_KEY"] = "my_secret_key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

db.init_app(app)

@app.route("/meals", methods=["POST"])
def create_meal():
    data = request.get_json()
    user = data.get("user")
    meal_name = data.get("meal_name")
    description = data.get("description", "")
    date_time = data.get("date_time")
    is_on_diet = data.get("is_on_diet")

    if not data:
        return jsonify({"message": "Dados incorretos ou incompletos!"}), 400
    
    date_time_converted = datetime.strptime(date_time, '%d/%m/%Y %H:%M')
    
    meal = Meal(user=user, meal_name=meal_name, description=description, date_time=date_time_converted, is_on_diet=is_on_diet)

    db.session.add(meal)
    db.session.commit()

    return jsonify({"message": f"Refeição {meal_name} adicionada com sucesso!"}), 201


@app.route("/meals/<username>", methods=["GET"])
def get_specific_meals_by_user(username):
    user = Meal.query.filter_by(user=username).first()
    user_meals = Meal.query.filter_by(user=username).all()

    if not user:
        return jsonify({"message": "Usuário não encontrado!"}), 404

    if not user_meals:
        return jsonify({"message": "Nenhuma refeição cadastrada para esse usuário!"}), 404
    
    return jsonify({"Refeições": [meal.to_dict() for meal in user_meals]})


@app.route("/meals/<int:meal_id>", methods=["GET"])
def get_specific_meal(meal_id):
    meal = Meal.query.get(meal_id)

    if not meal:
        return jsonify({"message": "Refeição não encontrada!"}), 404
    
    return jsonify(meal.to_dict())


@app.route("/meals/<int:id>", methods=["PUT"])
def update_especific_meal(id):
    data = request.get_json()
    meal = Meal.query.get(id)

    if not data:
        return jsonify({"message": "Dados incorretos!"}), 400

    if not meal:
        return jsonify({"message": "Refeição não encontrada!"}), 404
    
    date_time_converted = datetime.strptime(data.get("date_time"), '%d/%m/%Y %H:%M')
    
    meal.meal_name = data.get("meal_name")
    meal.description = data.get("description")
    meal.date_time = date_time_converted
    meal.is_on_diet = data.get("is_on_diet")

    db.session.commit()

    return jsonify({"message": "Dados alterados com sucesso!"})


@app.route("/meals/<int:id>", methods=["DELETE"])
def delete_specific_meal(id):
    meal = Meal.query.get(id)

    if not meal:
        return jsonify({"message": "Refeição não encontrada!"}), 404
    
    db.session.delete(meal)
    db.session.commit()

    return jsonify({"message": "Refeição deletada com sucesso!"})


if __name__ == "__main__":
    app.run(debug=True)