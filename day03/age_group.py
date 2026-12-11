#AGE GROUP 
def age_group(age):
    age = int(age)
    if age < 0 or age > 130:
        return "invalid"
    elif age >= 0 and age <= 12:
        return "child"
    elif age >= 13 and age <= 19:
            return "teen"
    elif age >= 20 and age <= 59:
            return "adult"
    elif age >= 60 and age <= 130:
        return "senior"
    
    return age

#print(age_group("130"))

assert age_group("130") == "senior"
assert age_group("-3") == "invalid"
assert age_group("5") == "child"
assert age_group("13") == "teen"
assert age_group("19") == "teen"
assert age_group("20") == "adult"
assert age_group("59") == "adult"
assert age_group("60") == "senior"
assert age_group("130") == "senior"
assert age_group("150") == "invalid"

print("ALL PASS")



