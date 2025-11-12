from flask import Flask, jsonify, request, render_template
from math import pow

app = Flask(__name__, template_folder="templates")

# -------------- ROUTE: Home --------------
@app.route("/")
def index():
    return render_template("index.html")

# -------------- API 1: BMI CALCULATOR --------------
@app.route("/api/bmi", methods=["POST"])
def calculate_bmi():
    data = request.json
    height = float(data.get("height"))
    weight = float(data.get("weight"))

    bmi = round(weight / pow(height / 100, 2), 2)

    if bmi < 18.5:
        category = "Underweight"
        advice = "Increase calorie intake with nutrient-rich foods."
    elif bmi < 25:
        category = "Normal Weight"
        advice = "Maintain with balanced diet and regular workouts."
    elif bmi < 30:
        category = "Overweight"
        advice = "Add moderate cardio and control portions."
    else:
        category = "Obese"
        advice = "Consult a nutritionist and start gradual exercise."

    return jsonify({
        "bmi": bmi,
        "category": category,
        "advice": advice
    })

# -------------- API 2: TDEE CALCULATOR --------------
@app.route("/api/tdee", methods=["POST"])
def calculate_tdee():
    data = request.json
    gender = data.get("gender")
    age = int(data.get("age"))
    height = float(data.get("height"))
    weight = float(data.get("weight"))
    activity = data.get("activity")

    bmr = 10 * weight + 6.25 * height - 5 * age + (5 if gender == "Male" else -161)
    multipliers = {
        "Sedentary": 1.2,
        "Lightly Active": 1.375,
        "Moderately Active": 1.55,
        "Very Active": 1.725,
        "Super Active": 1.9,
    }
    tdee = int(bmr * multipliers.get(activity, 1.2))

    return jsonify({"bmr": int(bmr), "tdee": tdee})

# -------------- API 3: CALORIE CALCULATOR --------------
@app.route("/api/calorie", methods=["POST"])
def calorie_calc():
    data = request.get_json()

    try:
        tdee = float(data.get("tdee") or 0)
    except ValueError:
        return jsonify({"error": "Invalid TDEE value"}), 400

    goal = data.get("goal", "Maintain")

    if tdee == 0:
        return jsonify({"error": "Please enter a valid TDEE"}), 400

    if goal == "Maintain":
        target_calories = tdee
    elif goal == "Lose":
        target_calories = tdee * 0.85
    else:
        target_calories = tdee * 1.15

    protein = round(target_calories * 0.3 / 4)
    carbs = round(target_calories * 0.45 / 4)
    fat = round(target_calories * 0.25 / 9)

    return jsonify({
        "target_calories": int(target_calories),
        "protein_g": protein,
        "carb_g": carbs,
        "fat_g": fat
    })
# -------------- RUN THE APP --------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)