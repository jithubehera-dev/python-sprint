#Bill rebuild

bill = float(input("Enter the bill amount:"))
tip = float(input("Enter the tip percentage:"))
people = int(input("Enter the number of people:"))

tip_amount = (bill*tip)/100
total_bill = bill+tip_amount
per_person = total_bill/people

print(f"Each person pays:{per_person:.2f}")
