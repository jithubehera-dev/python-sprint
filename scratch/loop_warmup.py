
# TIMES TABLE 
def times_table(n):
    output = ""
    for i in range(1,11):
        result = n * i
        output += f"{n} x {i} = {result}\n"
    return output

print(times_table(4))

# SUM OF NUMBERS 

def sum_to_n(n):
    total = 0
    for i in range(n+1):
        total += i
    return total 

print(sum_to_n(100))


# COUNTDOWN
def countdown():
    count = 5
    while count > 0:
        print(count)
        count -= 1
    print("Go!")

countdown()
                                


# EVEN LINE 
def even_line():
    for i in range(2, 21, 2):
        print(i, end=" ")


even_line()
                
