import numpy as np
import joblib

# load the trained model
model = joblib.load("trained_model.pkl")

# Function to convert HH.MM time (e.g., 6.30) → total minutes
def convert_to_minutes(time_float):
    hours = int(time_float)
    minutes = int((time_float - hours) * 100)
    return hours * 60 + minutes

# -------- Get User Input --------

# Wake-up time (HH.MM) → Wake_Up_Minutes
wake_input = float(input("⏰ Wake up time (HH.MM, e.g., 6.30): "))
wake_total_minutes = convert_to_minutes(wake_input)

# Other Inputs
bath = int(input("🛁 Did you take a bath? (1 = Yes, 0 = No): "))
prayer_morning = int(input("🙏 Morning prayer? (1 = Yes, 0 = No): "))
breakfast = int(input("🍳 Had breakfast? (1 = Yes, 0 = No): "))
day_type = int(input("📅 Day type (1 = Working, 0 = Holiday): "))

# Study Hours
study_before_lunch = float(input("📚 Study hours before lunch: ")) * 60
study_after_lunch = float(input("📚 Study hours after lunch: ")) * 60

exercise_duration = float(input("💪 Exercise duration (in hours): ")) * 60

prayer_evening = int(input("🕌 Evening prayer? (1 = Yes, 0 = No): "))
snacks = int(input("🍪 Had snacks? (1 = Yes, 0 = No): "))
study_after_snack = float(input("📖 Study hours after snacks: ")) * 60

dinner = int(input("🍽️ Had dinner? (1 = Yes, 0 = No): "))
social_media = float(input("📱 Social media usage (in hours): ")) * 60
talked_with_parents = int(input("👪 Talked with parents (in minutes): "))

total_study_hours = study_before_lunch + study_after_lunch + study_after_snack

# Sleep time (HH.MM) → Sleep_Minutes
sleep_input = float(input("🌙 Sleep time (HH.MM, e.g., 22.30): "))
sleep_total_minutes = convert_to_minutes(sleep_input)


# -------- Final Input List --------
user_input = [
    wake_total_minutes,     # Wake_Up_Minutes
    bath,                   # Bath
    prayer_morning,         # Prayer_Morning
    breakfast,              # Breakfast
    day_type,               # Day_Type
    study_before_lunch,     # Study_Before_Lunch
    study_after_lunch,      # Study_After_Lunch
    exercise_duration,      # Exercise_Duration
    snacks,                 # Snacks
    study_after_snack,      # Study_After_Snack
    prayer_evening,         # Prayer_Evening
    dinner,                 # Dinner
    sleep_total_minutes,    # Sleep_Minutes
    social_media,           # Social_Media_Hours
    talked_with_parents,    # Talked_With_Parents
    total_study_hours       # Total_Study_Hours
]

input_array = np.array(user_input).reshape(1, -1)

prediction = model.predict(input_array)
print(prediction)
output_labels = {
    0: "Needs Improvement😢",
    1: "Satisfactory😊",
    2: "Extra Ordinary😎"
}

print("\n🎯 Predicted Class: ", output_labels[prediction[0]])