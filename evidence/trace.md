# Predict-first Trace

## Original handwritten prediction

Relative photo/scan link, or dated TA verification note:
![Handwritten Trace Table](trace_photo.png)

### State Table Prediction

| `turn` | condition | `energy` before | `energy` after | `score` after | printed line |
|---:|---|---:|---:|---:|---|
| 1 | `1 % 2 == 0` (False) | 5 | 6 | 0 | `1 6 0` |
| 2 | `2 % 2 == 0` (True) | 6 | 4 | 4 | `2 4 4` |
| 3 | `3 % 2 == 0` (False) | 4 | 5 | 4 | `3 5 4` |
| 4 | `4 % 2 == 0` (True) | 5 | 3 | 7 | `4 3 7` |

## Actual output

```text
1 6 0
2 4 4
3 5 4
4 3 7
```

## Difference and corrected mental model

The predicted output matches the actual output line for line.

**Cell most likely to cause an error:**
The `score after` cell in turn 2 (`score = 4`). In turn 2 (`turn = 2`), `energy` is decremented by 2 first (`6 - 2 = 4`) and then `score` is updated with `score += energy` (`0 + 4 = 4`). A common mistake is adding the pre-modified `energy` value (6) instead of the newly updated `energy` value (4) to `score`, or confusing variable update sequence within conditional branches.
