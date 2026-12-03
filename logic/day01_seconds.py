seconds= int(input("Enter the seconds:"))

hours = 60*60

hour = seconds//hours
remaining = seconds % hours
minute = remaining//60
second = remaining % 60 

print(f"{hour}h {minute}m {second}s")
