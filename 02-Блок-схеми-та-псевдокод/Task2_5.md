# Task2_5 - Compute the number of digits of a natural number. Trace for 70500.

## Flowchart 

![Flowchart](Task2_5_flowchart.png)

## Pseudocode 

```text
BEGIN
  INPUT n
  c←0
  WHILE n>0 DO
    c←c+1
    n←n DIV 10
  END
  OUTPUT c
END
```

## Trace

|Step|n|Condition|Result|c|new n|
|---|---|---|---|---|---|
|0|70500|-|-|0|-|
|1|70500|n>0|yes|1|7050|
|2|7050|n>0|yes|2|705|
|3|705|n>0|yes|3|70|
|4|70|n>0|yes|4|7|
|5|7|n>0|yes|5|0|
|6|0|n>0|no|5|-|
