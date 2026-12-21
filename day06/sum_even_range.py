# SUM EVEN 
def sum_even_range(start, end):
    total = 0
    for num in range(start, end + 1):
        if num % 2 == 0:
            total += num
    return total

assert sum_even_range(1, 6) == 12
assert sum_even_range(4, 4) == 4
assert sum_even_range(5, 5) == 0
                                
