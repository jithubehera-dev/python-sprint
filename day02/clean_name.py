
def clean_name(text):
    clear_case = text.title().split()
    word_1 = clear_case[0]
    word_2 = clear_case[1]
    return f"{word_2}, {word_1}"

assert clean_name("JaNe DoE") == "Doe, Jane"
assert clean_name("JitHu BEHERA") == "Behera, Jithu"

