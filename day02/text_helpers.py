def clean_name(full_name):
    first,last = full_name.strip().split()
    return (f"{last.title()}, {first.title()}")

#print(clean_name("raVi  kuMAr"))
#print(clean_name("Sita  dAvI "))

assert clean_name("rAvi   kUMar") == "Kumar, Ravi"
assert clean_name("siTa devI") == "Devi, Sita"

