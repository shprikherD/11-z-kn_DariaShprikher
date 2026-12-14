# Task2_1 - Find the maximum of three numbers. Trace for (5, 9, 2). 

## Flowchart

![Flowchart](Task2_1_flowchart.png)

## Pseudocode

```text
BEGIN
  INPUT a,b,c
  m←a
  IF b>m THEN
    m←b
  END
  IF c>m THEN
    m←c
  END
  OUTPUT m
END
```

## Trace

|Step|a|b|c|Condition|Result|m|
|---|---|---|---|---|---|---|
|0|5|9|2|-|-|5|
|1|5|9|2|b>m|yes|9|
|2|5|9|2|c>m|no|9|

**Output:** 9

