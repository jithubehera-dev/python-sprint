#Meal label

def convert_time_to_hours(time_str):
    hours, minutes = time_str.strip().split(":")
    return float(hours) + float(minutes)/60

def get_meal_label(time_str):
    t = convert_time_to_hours(time_str)
    if 7.0 <= t <= 8.0:
        return "Breakfast time"
    elif 12.0 <= t <= 13.0:
        return "Lunch time"
    elif 18.0 <= t <= 19.0:
        return "Dinner time"
    else:
        return ""

#print(get_meal_label("7:30"))

assert convert_time_to_hours("7:30") == 7.5
assert convert_time_to_hours("12:15") == 12.25
assert get_meal_label("7:00") == "Breakfast time"
assert get_meal_label("7:30") == "Breakfast time"
assert get_meal_label("12:45") == "Lunch time"
assert get_meal_label("18:00") == "Dinner time"
assert get_meal_label("15:00") == ""

