# Task2_3 - Compute n! (factorial). Trace for n = 5.

## Flowchart

![Flowchart](Task2_3_flowchart.png)

## Pseudocode

```text
BEGIN
  INPUT n
  f←1
  i←1
  WHILE i<=n DO
    f←f*i
    i←i+1
  END
  OUTPUT f
END
```

## Trace

|Step|n|i|Condition|Result|f|
|---|---|---|---|---|---|
|0|5|1|-|yes|1|
|1|5|1|1<=5|yes|1|
|2|5|2|2<=5|yes|2|
|3|5|3|3<=5|yes|6|
|4|5|4|4<=5|yes|24|
|5|5|5|5<=5|yes|120|
|6|5|6|6<=5|no|120|