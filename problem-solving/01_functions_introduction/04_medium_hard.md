# Problem 04: Calculate the Average of Numbers

## 1. Problem Information

- Difficulty: Medium–Hard
- Topic: Functions, Lists, Parameters, Return Values, Conditional Statements

## 2. Problem Statement

Write a function named calculate_average that accepts a list
of numbers and returns their arithmetic mean.

If the list is empty, return "Empty list".

## 3. Requirements

1. Define calculate_average.
2. Accept a list through a parameter.
3. Check whether the list is empty.
4. Calculate the sum of the numbers.
5. Calculate the average.
6. Return the result.

## 4. Expected Output

20.0
10.0
Empty list

## 5. Solution

See the corresponding Python file:
04_medium_hard.py

## 6. Solution Explanation

- len() determines the number of elements.
- sum() calculates the total.
- An empty-list check prevents division by zero.
- The average is calculated by dividing the sum by the length.
- return sends the result back to the caller.

## 7. Test Cases

| Test ID | Input | Expected Result |
|---|---|---|
| TC01 | [10, 20, 30] | 20.0 |
| TC02 | [5, 15] | 10.0 |
| TC03 | [] | Empty list |
| TC04 | [100] | 100.0 |
| TC05 | [-10, 10] | 0.0 |

## 8. Common Mistakes

- Dividing by zero when the list is empty.
- Using the wrong number of elements.
- Forgetting to return the calculated average.

## 9. Key Takeaways

- Functions can process lists.
- Built-in functions can simplify calculations.
- Conditional checks help handle edge cases.
- Return values can be reused by other parts of a program.

## 10. Reflection

I learned how to combine lists, functions, calculations,
and conditional checks in one reusable solution.