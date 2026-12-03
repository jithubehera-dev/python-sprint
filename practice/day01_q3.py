name = input("Enter your name:")
age = int(input("Enter your age:"))
year = int(input("Enter present year:"))



years_left = 100-age

age_100_year = year+years_left

print(f"{name.strip().title()} turns 100 in {age_100_year}")
