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

## Topic 3: Conditionals, Boolean Logic & Pattern Matching

- **Branch Priority (`if` / `elif` / `else`):** Order specific conditions before broad ones (`startswith("hello")` before `startswith("h")`) because Python stops at the first `True` branch.
- **Chained Comparisons:** Write ranges in ascending order with `<=` (`7.0 <= t <= 8.0`) instead of repeating the variable with `and`.
- **Exact String & Return Contracts:** Match exact return types (`0` vs `"0"`) and casing (`"Yes"` vs `"YES"`, `"breakfast time"` vs `"Breakfast time"`) before running `assert` gates.
- **Delimiter Mismatch (`ValueError`):** Calling `.split(" ")` or `.split(" : ")` on `"7:30"` fails with `not enough values to unpack`; match the exact separator (`":"`).
- **Missing Colon / Indentation:** Omitting `:` after `if`/`elif`/`else` raises `SyntaxError`; inconsistent block spacing raises `IndentationError`.


