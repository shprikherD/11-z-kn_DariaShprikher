# Task2_6 - Compute a^n for an integer n ≥ 0 without using the exponentiation operator. Trace for a = 3, n = 4.

## Flowchart

![Flowchart](Task2_6_flowchart.png)

## Pseudocode

```text
BEGIN
  INPUT a
  INPUT n
  p=1
  i=1
  WHILE i<=n DO
    p=p*a
    i=i+1
  End
  OUTPUT p
END
```

# Trace

|Step|a|n|i|Condition|Result|p|
|---|---|---|---|---|---|---|
|0|3|4|1|-|-|1|
|1|3|4|1|i<=n|yes|3|
|2|3|4|2|i<=n|yes|9|
|3|3|4|3|i<=n|yes|27|
|4|3|4|4|i<=n|yes|81|
|5|3|4|5|i<=n|no|81|
