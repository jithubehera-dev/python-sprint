# FORMAT BADGE
def format_badge(full_name, role = "intern"):
    full_name = full_name.strip().title()
    role = role.strip().upper()
    return f"{full_name} [{role}]"
    

print(format_badge(" ravi kumar ", "dev"))
print(format_badge("anita  "))



# EXTRACT DOMAIN
def extract_domain(email):
    email = email.strip().lower()
    parts = email.split("@")
    domain = parts[1]
    return domain

print(extract_domain("Jithu.behera@Gmail.com"))
print(extract_domain("jihu-dev@google.com"))



# MIN MAX OF FOUR NUMBERS

def min_max_four(a, b, c, d):
    smallest = a
    largest = a
    if b < smallest:
        smallest = b
    if b > largest:
        largest = b
    if c < smallest:
        smallest = c
    if c > largest:
        largest = c
    if d < smallest:
        smallest = d
    if d > largest:
        largest = d
    return (smallest,largest)

print(min_max_four(7,6,4,1))
    
