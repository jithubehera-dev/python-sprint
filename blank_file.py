# BILL SPLITTER
bill = float(input("Enter the bill amount:"))
tip = float(input("Enter the tip percentage:"))
people = int(input("Enter the number of people:"))

tip_amount= (bill*tip)/100
total_bill = bill+tip_amount
per_person = total_bill/people

print(f" Each person pays:{per_person}")
#assert per_person == 330.0


# CLEAN NAME 
raw = ' rAVI kuMAR '
name = raw.strip().title()
print(f" Hello {name}!")

#SECONDS TO HMS
seconds = 3725  
hours = seconds//3600
rem = seconds%3600
minutes = rem//60
seconds = rem%60

print(f" {hours} h {minutes} m {seconds} s")

