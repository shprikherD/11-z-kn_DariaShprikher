# Task2_7 - Find the greatest common divisor of two natural numbers (the Euclidean algorithm with subtraction). Trace for (48, 18).

## Flowchart 

![Flowchart](Task2_7_flowchart.png)

## Pseudocode

```text
BEGIN
  INPUT a
  INPUT b
  WHILE a≠b DO
    IF a>b THEN
      a←a-b
    ELSE 
      b←b-a
    END
  END
  OUTPUT a
END
```

## Trace

|Step|a|b|new a|new b|
|---|---|---|---|---|
|1|48|18|30|18|
|2|30|18|12|18|
|3|12|18|12|6|
|4|12|6|6|6|
|5|6|6|-|-|