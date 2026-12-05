# Grade Checker Plan

1. Ask for the marks for Intro to Computing, Precalculus I, and FDE I in that order. Convert each entry to a whole number.
2. After reading all three marks, check that each is between 0 and 100, inclusive. For every mark outside that range, display “Invalid mark for [course name]. Enter a mark from 0 to 100.” Then end the program.
3. For each course, check these grade cutoffs from highest to lowest and use the first one the mark meets. A+ starts at 85, A at 80, B+ at 75, B at 70, C+ at 65, C at 60, D+ at 55, and D at 50. A mark below 50 earns E.
4. Mark each course as Pass if the mark is at least 55. Otherwise, mark it as Fail.
5. Add the three marks and divide by 3 to get the average.
6. Set the overall verdict to Pass if all three courses passed and the average is at least 55. Otherwise, set it to Fail.
7. Display the course names, letter grades, and pass or fail results. Then display the average as a whole percentage by dropping the decimal part, followed by the overall verdict.