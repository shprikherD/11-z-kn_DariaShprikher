# Task2_4 - Compute the sum of the digits of a natural number. Trace for 1234.

## Flowchart

![Flowchart](Task2_4_flowchart.png)

## Pseudocode

```text
BEGIN
  INPUT n
  s←0
  WHILE n>0 DO
    d←n MOD 10
    s←s+d
    n←n DIV 10
  END
  OUTPUT s
END
```

## Trace

|Step|n|Condition|Result|d|s|New n|
|---|---|---|---|---|---|--|
|0|1234|-|-|-|0|-|
|1|1234|n>0|yes|4|4|123|
|2|123|n>0|yes|3|7|12|
|3|12|n>0|yes|2|9|1|
|4|1|n>0|yes|1|10|0|
|5|0|n>0|no|-|10|-|