def greet(name,greeting = "Hello"):

    clear_name = name.strip().title()
    clear_greeting = greeting.strip().title()
    return f"{clear_greeting}, {clear_name}!"

#
assert greet("mAYA", "nAMAsTE") == "Namaste, Maya!"
assert greet("jIThU", "Good MORNING") == "Good Morning, Jithu!"
assert greet("ravi") == "Hello, Ravi!"

