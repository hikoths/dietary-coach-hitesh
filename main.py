from flask import Flask, render_template, request, jsonify
import random
from datetime import datetime

app = Flask(__name__)

# --- COMPLETE DATA STORE ---
MEAL_PLANS = {
    "Weight Loss": {
        "Meals": {"Breakfast": "Egg whites & Berries", "Lunch": "Grilled Chicken Salad", "Dinner": "Salmon & Steamed Broccoli", "Snack": "Almonds"},
        "Shopping": ["Egg whites", "Berries", "Chicken", "Mixed Greens", "Salmon", "Broccoli", "Almonds"],
        "Tip": "Drink water 20 mins before meals to stay full."
    },
    "Muscle Gain": {
        "Meals": {"Breakfast": "Protein Oats", "Lunch": "Turkey & Avocado Wrap", "Dinner": "Beef & Brown Rice", "Snack": "Cottage Cheese"},
        "Shopping": ["Oats", "Protein Powder", "Turkey", "Avocado", "Lean Beef", "Brown Rice"],
        "Tip": "Eat protein every 3-4 hours."
    },
    "Mediterranean": {
        "Meals": {"Breakfast": "Greek Yogurt & Walnuts", "Lunch": "Chickpea Salad", "Dinner": "Baked Cod & Zucchini", "Snack": "Olives"},
        "Shopping": ["Yogurt", "Walnuts", "Chickpeas", "Feta", "Cod", "Zucchini", "Olive Oil"],
        "Tip": "Focus on healthy fats like extra virgin olive oil."
    },
    "Vegan": {
        "Meals": {"Breakfast": "Tofu Scramble", "Lunch": "Quinoa & Black Beans", "Dinner": "Lentil Curry", "Snack": "Apple & PB"},
        "Shopping": ["Tofu", "Spinach", "Quinoa", "Black Beans", "Lentils", "Coconut Milk"],
        "Tip": "Nutritional yeast adds B-vitamins and a cheesy flavor!"
    }
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/plan', methods=['POST'])
def plan():
    goal = request.form.get('goal')
    selected = MEAL_PLANS.get(goal)
    return render_template('plan_display.html', plan=selected, goal=goal)

@app.route('/calculate_sleep', methods=['POST'])
def sleep_logic():
    t1 = datetime.strptime(request.form.get('bedtime'), '%H:%M')
    t2 = datetime.strptime(request.form.get('wakeup'), '%H:%M')
    hours = (t2 - t1).seconds / 3600
    if hours < 0: hours += 24
    score = max(0, min(100, round(100 - (abs(8 - hours) * 12))))
    return jsonify({"hours": round(hours, 1), "score": score})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
