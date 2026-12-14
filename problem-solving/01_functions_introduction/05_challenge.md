# Problem 05: Student Grade Analyzer

## 1. Problem Information

- Difficulty: Challenge
- Topic: Functions, Lists, Dictionaries, Conditional Statements,
  Built-in Functions, Return Values

## 2. Problem Statement

Write a function named analyze_grades that accepts a list
of student grades.

The function must calculate the average, highest grade,
lowest grade, and student status.

It must return the results in a dictionary.

If the list is empty, return "No grades available".

## 3. Requirements

1. Define analyze_grades.
2. Accept a list of grades.
3. Handle empty lists.
4. Calculate the average.
5. Find the highest and lowest grades.
6. Determine the student status.
7. Return the results in a dictionary.

## 4. Expected Output

{
    'average': 92.5,
    'highest': 100,
    'lowest': 85,
    'status': 'Excellent'
}

## 5. Solution

See the corresponding Python file:
05_challenge.py

## 6. Solution Explanation

- sum() calculates the total grades.
- len() counts the grades.
- max() finds the highest grade.
- min() finds the lowest grade.
- Conditional statements determine the status.
- A dictionary organizes the returned results.

## 7. Test Cases

| Test ID | Input | Expected Status |
|---|---|---|
| TC01 | [95, 85, 90, 100] | Excellent |
| TC02 | [80, 80, 80] | Very Good |
| TC03 | [70, 70, 70] | Good |
| TC04 | [50, 50, 50] | Pass |
| TC05 | [20, 30, 40] | Fail |
| TC06 | [] | No grades available |

## 8. Common Mistakes

- Incorrect condition ordering.
- Forgetting to handle empty lists.
- Returning incomplete dictionary information.
- Confusing the average with the total.

## 9. Key Takeaways

- Functions can combine several operations.
- Dictionaries can organize multiple results.
- Built-in functions simplify data processing.
- Conditional logic can classify calculated values.

## 10. Reflection

I practiced combining functions, lists, dictionaries,
calculations, and conditional statements in one problem.