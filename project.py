def calculate_bmi(weight, height):
    """Calculate BMI"""
    return weight / (height ** 2)


def bmi_category(bmi):
    """Categorize BMI result"""
    if bmi < 20:
        return "Underweight"
    elif 20 <= bmi < 35:
        return "Normal weight"
    elif 35 <= bmi < 50:
        return "Overweight"
    else:
        return "Obese"


def calculate_bmr(weight, height_cm, age, gender):
    """Calculate BMR using Mifflin-St Jeor Equation"""
    if gender.lower() == "male":
        return 10 * weight + 6.25 * height_cm - 5 * age + 5
    else:
        return 10 * weight + 6.25 * height_cm - 5 * age - 161


def calculate_daily_calories(bmr, activity_level):
    """Daily calorie needs based on activity multiplier"""
    activity_multipliers = {
        1: 1.2,     
        2: 1.375,    
        3: 1.55,    
        4: 1.725,    
        5: 1.9       
    }
    return bmr * activity_multipliers.get(activity_level, 1.2)


def get_health_recommendations(category):
    """Return recommendations based on BMI category"""
    recommendations = {
        "Underweight": [
            "Eat more frequent nutritious meals.",
            "Increase intake of proteins and healthy fats.",
            "Perform strength training exercises."
        ],
        "Normal weight": [
            "Maintain a balanced diet.",
            "Continue regular physical activity.",
            "Keep monitoring your weight monthly."
        ],
        "Overweight": [
            "Reduce sugary and fried foods.",
            "Increase cardio exercises like jogging or cycling.",
            "Focus on portion control."
        ],
        "Obese": [
            "Consult a doctor or dietician if possible.",
            "Follow a calorie-deficit diet.",
            "Engage in 45–60 minutes of daily exercise.",
            "Avoid processed foods completely."
        ]
    }

    return recommendations.get(category, [])


def main():
    print("\n===========================================")
    print(" SMART WEIGHT ANALYSIS & HEALTH RECOMMENDATION SYSTEM")
    print("===========================================\n")

    
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    gender = input("Enter your gender (male/female): ")

    height_cm = float(input("Enter height in cm: "))
    height_m = height_cm / 100
    weight = float(input("Enter weight in kg: "))

    print("\nActivity Levels:")
    print("1. Sedentary (little or no exercise)")
    print("2. Lightly active (1–3 days/week)")
    print("3. Moderately active (3–5 days/week)")
    print("4. Very active (6–7 days/week)")
    print("5. Super active (intense physical job or training)")
    activity_level = int(input("Choose your activity level (1-5): "))

    bmi = calculate_bmi(weight, height_m)
    category = bmi_category(bmi)
    bmr = calculate_bmr(weight, height_cm, age, gender)
    daily_calories = calculate_daily_calories(bmr, activity_level)


    print("\n-------------------------------------------")
    print(f"Hello, {name}!")
    print(f"Your BMI: {bmi:.2f}")
    print(f"Weight Category: {category}")
    print(f"Your BMR: {bmr:.2f} calories/day")
    print(f"Daily Calorie Requirement: {daily_calories:.2f} calories/day")
    print("-------------------------------------------")

    print("\n Health Recommendations:")
    for rec in get_health_recommendations(category):
        print(f"- {rec}")

    print("\n-------------------------------------------")
    print("        Stay Healthy ")
    print("-------------------------------------------\n")


if __name__ == "__main__":
    main()
