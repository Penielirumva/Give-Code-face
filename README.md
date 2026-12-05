# Grade Checker

**Name:** Irunva Peniel  
**Cohort:** A  
**Course:** CS 111, Introduction to Computing  
**Assignment:** Give Your Code a Face  
**Chosen brief:** Grade Checker

## Live App

Open the Grade Checker: https://cs111-grade-checker-ei8ny3.alluringoatcake6.chatgpt.site/

## What the Program Does

The Grade Checker accepts whole-number marks from 0 to 100 for Intro to Computing, Precalculus I, and FDE I. It shows each course’s letter grade and pass or fail result, followed by the average and overall verdict. If a mark is outside the valid range, the program names the affected course.

A mark of 55% (D+) or higher passes a course. An overall Pass requires all three courses to pass and the average to be at least 55%. The displayed average drops the decimal part without rounding.

## How to Run the Python Program

1. Open the `Give-code-face` folder in VS Code.
2. Open the terminal and run `python main.py`.
3. Enter the marks for Intro to Computing, Precalculus I, and FDE I in that order. Press Enter after each mark.

## Test Results

Marks and grades are listed in course order. **P** means Pass and **F** means Fail. Each output ends with the displayed average and overall verdict.

| Test       | Marks       | Python output            | Website output           
| ---------- | ----------- | ------------------------ | ------------------- 
| Normal     | 90, 89, 78  | A+ P, A+ P, B+ P; 85% P  | A+ P, A+ P, B+ P; 85% P  


| Pass cutoff| 55, 55, 55  | D+ P, D+ P, D+ P; 55% P  | D+ P, D+ P, D+ P; 55% P  


| One fail   | 80, 70, 45  | A P, B P, E F; 65% F     | A P, B P, E F; 65% F     


|Valid limits | 0, 100, 60 | E F, A+ P, C P; 53% F    | E F, A+ P, C P; 53% F    


| Invalid    | 70, -5, 60  | Precalculus I error      | Precalculus I error     

Both versions use the same message for the invalid mark:

> Invalid mark for [Course Name]  for example Precalculus I. Enter a mark from 0 to 100.

## Reflection

The website uses the same grade cutoffs, pass mark, and average calculation as my Python program. Three fields replaced the terminal prompts. Both versions follow the same grading rules, including the error for a negative Precalculus I mark. The AI added a message for blank or decimal entries. That was useful because Python gives a conversion error for those inputs, while the website tells users what to enter. Students could use it to check their grades. Before sharing it, I would confirm the pass rules for each course and explain why the displayed average drops the decimal part without rounding.