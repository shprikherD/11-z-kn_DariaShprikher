# Task2_10 - Compute the sum of the series 1 + 1/2 + 1/3 + … + 1/n. Trace for n = 4.

## Flowchart

![Flowchart](Task2_10_flowchart.png)

## Pseudocode

```text
BEGIN
  INPUT n
  s ← 0; i ← 1
  WHILE i ≤ n DO
    s ← s + 1 / i
    i ← i + 1
  END
  OUTPUT s
END
```

## Trace

|Step|i|s|i ≤ n|
|---|---|---|---|
|0|1|0|yes|
|1|2|1|yes|
|2|3|1.5|yes|
|3|4|1.833333...|yes|
|4|5|2.083333...|no|
