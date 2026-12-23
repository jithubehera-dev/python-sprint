# GRADE SCORE 
def grade_score(score):
    if score < 0 or score > 100:
        grade = "invalid"
    elif score >= 90:
        grade = "A"
    elif score >= 75:
        grade =  "B"
    elif score >= 50:
        grade =  "C"
    else:
        grade =  "fail"
    return f"Grade:{grade}"
#grade = grade_score(90)
assert grade_score(78) == "Grade:B"
assert grade_score(-1) == "Grade:invalid"
assert grade_score(45) == "Grade:fail"
assert grade_score(97) == "Grade:A"


# SHIPPING COST 
def shipping_cost(weight, is_express):
    if weight <= 0:
        return "invalid"
    elif weight <= 5:
        cost = 50
    elif weight <= 20:
        cost = 100
    else:
        cost = 200
        
    if is_express:
        cost += 100
    return cost


assert shipping_cost(4,True) == 150
assert shipping_cost(3,False) == 50
assert shipping_cost(21,False) == 200
assert shipping_cost(-1,True) == "invalid"


# COUNT DIGITS
#def count_digits(n: int):









def atm_withdraw(balance: int):
    if balance < 0:
        return "ValueError(Initial balance cannot be negative)"
    while True:
        amount = int(input("Enter amount (0 to exit):"))
        if amount == 0:
            print("Exiting....")
            break
        elif amount < 0:
            print("Invalid amount")
            continue
        elif amount > balance:
            print("Insufficient funds")
            continue
        else:
            balance -= amount
            print(f"Withdrawn: {amount} | Remaining: {balance}")

    return balance

print(atm_withdraw(500))
        
    
    
