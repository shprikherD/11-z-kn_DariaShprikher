# Task2_9 - Check whether a natural number is prime. Trace for 21.

## Flowchart

![Flowchart](Task2_9_flowchart.png)

## Pseudocode

```text
BEGIN
  INPUT n
  IF n < 2 THEN
    OUTPUT "not prime"
  ELSE
    d ← 2
    WHILE d * d ≤ n AND n MOD d ≠ 0 DO
      d ← d + 1
    END
    IF d * d > n THEN
      OUTPUT "prime"
    ELSE
      OUTPUT "not prime"
    END
  END
END
```

## Trace

Input: n = 21

|Step|d|d * d ≤ n|n MOD d|n MOD d ≠ 0|
|---|---|---|---|---|
|0|2|yes|1|yes|
|1|3|yes|0|no|

Output: not prime
