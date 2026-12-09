# Python Sprint Engineering Notes

## Topic 1: Variables, Types & Strings
- `input()` always returns a `str`; wrap with `int()` or `float()` before doing math.
- Integer division (`//`) gives the whole quotient; modulo (`%`) gives the remainder.
- String cleanup chain: `.strip().split()` removes outer spaces and collapses multiple inner spaces into a list of words.
- F-string formatting: `{amount:,.2f}` adds comma separators and 2 decimal places.

## Topic 2: Functions, Default Arguments & Scope
- **Function Mental Model:** Parameters `(...)` are input slots; `return` hands the finished value out so callers can store it in a variable or test it with `assert`.
- **`return` vs `print`:** `print()` only displays text on screen and hands back `None`. Pure functions `return` raw values (`float`, `int`, `str`) without `input()` or `print()` inside them.
- **Local Scope:** Variables created inside a `def` block exist only inside that block (`NameError` if accessed outside).
- **Unreachable Code:** Anything written below `return` inside the same block never executes.
- **Default Parameters:** Always place parameters with defaults after required parameters (`def split_bill(bill, tip_percent=10, people=2):`).
- **Automated Verification:** `assert expr == expected` exits silently when true and raises `AssertionError` on any mismatch (including extra spaces).
- **Operator Precedence (`Logic Error`):** Wrap addition in parentheses (`(a + b) / 2`) so `/` does not execute before `+`.
- **String Quotes in `assert` (`SyntaxError`):** Always wrap expected string outputs in `"..."` inside `assert` checks.
- **Variable Shadowing:** Variables assigned inside a `def` block stay local and do not overwrite outer variables with the same name.

## Day 3 Engineering Log — Conditionals (`if`, `elif`, `else`)

### What I Built
Today I built five pure conditional functions inside `day03/` (`deep.py`, `bank.py`, `extensions.py`, `interpreter.py`, and `meal.py`). Each function cleans raw string input, evaluates conditions using comparison and logical operators, and returns an exact value verified by automated `assert` gates.

### Bug I Hit & Root Cause
In `meal.py`, I wrote `time_str.strip().split(" : ")` with spaces around the colon instead of `.split(":")`, causing a `ValueError: not enough values to unpack`. I also caught an off-by-one boundary error on `"7:00"` by using `<` instead of `<=`.

### Key Rule Learned
When combining checks with `or`, you must repeat the full comparison on each side (for example, `answer == "42" or answer == "forty-two"`). In addition, `.split(separator)` must match the exact delimiter without extra spaces, and boundary values must use `<=` or `>=`.
