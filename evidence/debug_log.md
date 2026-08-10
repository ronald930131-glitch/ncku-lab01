# Traceback and Repair Log

## Observation and exception type

The final line of the traceback reported:
`TypeError: score must be an int (bool is excluded)`

Full traceback observed:
```text
Traceback (most recent call last):
  File "C:\Users\bovil\lab01\lab01-work\src\lab01.py", line 38, in <module>
    print(format_student_record("Lin", "eighty"))
          ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\bovil\lab01\lab01-work\src\lab01.py", line 33, in format_student_record
    classification = classify_score(score)
  File "C:\Users\bovil\lab01\lab01-work\src\lab01.py", line 11, in classify_score
    raise TypeError("score must be an int (bool is excluded)")
TypeError: score must be an int (bool is excluded)
```

## First relevant frame in my code

- **Top-level entry point:** `src/lab01.py`, line 38 in `<module>` calling `format_student_record("Lin", "eighty")`.
- **First location in my code to inspect:** `src/lab01.py`, line 38 where caller passed `"eighty"` (a string) instead of an integer.

## Smallest reproducible case

`format_student_record("Lin", "eighty")`

## Hypothesis and evidence

- **Classification:** Type failure (`TypeError`).
- **Why:** The argument `"eighty"` is of type `str` instead of `int`. The contract explicitly specifies that `score` must be an integer and raises `TypeError` for non-integer types.
- **Repair location:** Caller boundary (at line 38 of caller code).
- **Contract reasoning:** The public contract for `format_student_record` and `classify_score` explicitly requires `score` to be an `int`. The function correctly enforced its contract by raising `TypeError`; the caller broke the contract by passing a string `"eighty"` instead of `80`.

## Minimal repair and verification command

### Before-and-after diff

```diff
-if __name__ == "__main__":
-    print(format_student_record("Lin", "eighty"))
```

### Verification Command & Output

Command: `python -m pytest -q`

```text
.....................                                                    [100%]
21 passed in 0.04s
```

