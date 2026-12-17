def grade_check(grade):
    if grade >= 90:
        return "A"
    elif grade >= 75:
        return "B"
    elif grade >= 50:
        return "C"
    else:
        return "F"

assert grade_check(90)  == "A"
assert grade_check(89) == "B"
assert grade_check(75) == "B"
assert grade_check(74) == "C"
assert grade_check(45) == "F"
