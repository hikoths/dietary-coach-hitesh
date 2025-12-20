
MEAL_PLANS = {
    "Weight Loss": {import random  # Make sure this is at the very top of your file

# A list of general healthy tips
GENERAL_TIPS = [
    "Drink a glass of water before every meal to stay hydrated.",
    "Try to eat without distractions like your phone or TV.",
    "Aim for 7-9 hours of sleep to help regulate hunger hormones.",
    "Take a 10-minute walk after your largest meal of the day.",
    "Eat slowly; it takes about 20 minutes for your brain to realize you're full.",
    "Focus on fiber! It keeps you full longer and supports gut health.",
    "If you're craving sugar, try a piece of fruit first.",
    "Prepare your meals in advance to avoid impulsive fast-food choices."
]

@app.route('/plan', methods=['POST'])
def show_plan():
    user_goal = request.form.get('goal')
    selected_plan = MEAL_PLANS.get(user_goal)
    
    # This picks a NEW tip every time this function runs (every refresh)
    daily_tip = random.choice(GENERAL_TIPS)
    
    return render_template('plan_display.html', 
                           plan=selected_plan, 
                           goal=user_goal, 
                           tip=daily_tip) # Pass the random tip here
        "Breakfast": "Greek yogurt with berries and a sprinkle of chia seeds.",
        "Lunch": "Grilled chicken salad with balsamic vinaigrette.",
        "Dinner": "Baked salmon with steamed broccoli and quinoa.",
        "Snack": "A small apple with 10 almonds.",
        "Tip": "Drink a full glass of water 20 minutes before every meal to help control appetite naturally."
    },
    "Muscle Gain": {
        "Breakfast": "Oatmeal with protein powder, banana, and peanut butter.",
        "Lunch": "Turkey breast wrap with avocado and a side of black beans.",
        "Dinner": "Lean beef stir-fry with brown rice and mixed vegetables.",
        "Snack": "Cottage cheese or a protein shake.",
        "Tip": "Consistency is key! Aim for 0.8g to 1g of protein per pound of body weight to support muscle repair."
    },
    "Vegan": {
        "Breakfast": "Tofu scramble with spinach and whole-grain toast.",
        "Lunch": "Chickpea curry with brown rice.",
        "Dinner": "Lentil pasta with marinara and roasted zucchini.",
        "Snack": "Hummus with carrot sticks.",
        "Tip": "Pair your iron-rich plant foods (like lentils) with Vitamin C (like lemon juice) to increase absorption."
    },
    "Low Carb": {
        "Breakfast": "Two-egg omelet with spinach, mushrooms, and feta cheese.",
        "Lunch": "Grilled shrimp over mixed greens with avocado.",
        "Dinner": "Baked lemon-herb chicken thighs with cauliflower mash.",
        "Snack": "A handful of walnuts.",
        "Tip": "Keep an eye on hidden sugars in condiments like ketchup and balsamic glaze."
    },
    "Mediterranean": {
        "Breakfast": "Greek yogurt topped with blueberries and walnuts.",
        "Lunch": "Chickpea and feta salad with a lemon-herb vinaigrette.",
        "Dinner": "Pan-seared salmon with roasted zucchini and couscous.",
        "Snack": "A small bowl of mixed olives.",
        "Tip": "Use Extra Virgin Olive Oil as your primary source of fat; it's the cornerstone of heart health in this diet."
    }
}
