def slug(text):
    text_case = text.lower().split()
    clear_case = "-".join(text_case)
    return clear_case

assert slug("python For Beginners") == "python-for-beginners"
assert slug("HELLO WORLD AGAIN") == "hello-world-again"




def min_max(a,b,c):
    smallest = a
    biggest = a
    if b < smallest:
        smallest = b
    if b > biggest:
        biggest = b
    if c < smallest:
        smallest = c
    if c > biggest:
        biggest = c
    return smallest , biggest

assert min_max(3,8,9) == (3,9)
assert min_max(9,3,5) == (3,9)
assert min_max(5,5,5) == (5,5)
assert min_max(-2,0,-7) == (-7,0)

def full(first, last):
    return f"{first} {last}"

assert full("Ravi", "Kumar") == "Ravi Kumar"
assert full("Jithu", "Behera") == "Jithu Behera"

