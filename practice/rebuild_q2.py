number = int(input("Enter your number:"))

hundred = number//100
tens = (number%100)//10
ones = number%10

reverse_number = (ones*100)+ (tens*10)+hundred

number_sum = hundred+tens+ones

print(f"reversed_number: {reverse_number}")
print(f"numbers_sum: {number_sum}")
