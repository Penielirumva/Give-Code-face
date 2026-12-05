# Grade Checker Plan

```mermaid
flowchart TD
    start([Start]) --> input["Read whole-number marks for Intro to Computing, Precalculus I, and FDE I"]
    input --> valid{"Are all three marks between 0 and 100 inclusive?"}

    valid -->|No| error["For each invalid mark, display the course name and the valid range"]
    error --> stop([End])

    valid -->|Yes| grade["Assign each course a letter grade using the cutoffs below"]
    grade --> course["Mark each course Pass at 55 or above, otherwise Fail"]
    course --> avg["Add the three marks and divide by 3"]
    avg --> overall{"Did all three courses pass and is the average at least 55?"}

    overall -->|Yes| pass["Set overall verdict to Pass"]
    overall -->|No| fail["Set overall verdict to Fail"]

    pass --> output["Show each course grade and result, the whole-number average, and the overall verdict"]
    fail --> output
    output --> stop

    classDef decision fill:#fef3c7,stroke:#a16207,color:#422006
    classDef success fill:#dcfce7,stroke:#15803d,color:#14532d
    classDef problem fill:#fee2e2,stroke:#b91c1c,color:#7f1d1d
    class valid,overall decision
    class pass success
    class error,fail problem
```

## Letter Grade Cutoffs

Check the cutoffs from highest to lowest and assign the first grade the mark qualifies for.

- A+: 85 or higher
- A: 80 or higher
- B+: 75 or higher
- B: 70 or higher
- C+: 65 or higher
- C: 60 or higher
- D+: 55 or higher
- D: 50 or higher
- E: Below 50

## Output Details

Display the average as a percentage by dropping the decimal part without rounding.

For an out-of-range mark, display: “Invalid mark for [course name]. Enter a mark from 0 to 100.”
