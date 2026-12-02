number = int(input("Enter your number:"))
hundreds = number//100
tens = number%100
tens2 =  tens//10
ones = tens % 10
print(f"reversed_number: {ones*100 + tens2*10+hundreds*1}")
print(hundreds+tens2+ones)
