# Problem 05: Advanced Student Report Generator

## Difficulty
Challenge

## Problem Description

Create a flexible student report generator that accepts:
- A required student name.
- A variable number of subject scores.
- A keyword-only passing score.
- A variable number of additional student details.

The function should validate inputs, calculate student statistics,
determine the academic status, and return a structured report.

## Function Signature

def generate_student_report(
    name,
    *scores,
    passing_score=50,
    **details
):
    pass
## Requirements

1. Validate the student name.
2. Collect scores using *args.
3. Require at least one score.
4. Validate score types and ranges.
5. Use passing_score as a keyword-only parameter.
6. Collect additional information using **kwargs.
7. Calculate total, average, highest, and lowest scores.
8. Determine the student's academic status.
9. Return a structured dictionary.

## Grading Rules

| Average | Status |
|---|---|
| >= 90 | Excellent |
| >= 80 | Very Good |
| >= 70 | Good |
| >= passing_score | Pass |
| Otherwise | Fail |

## Concepts Practiced

- Function Parameters
- Default Parameters
- *args
- **kwargs
- Keyword-only Parameters
- Tuples
- Dictionaries
- Input Validation
- Exceptions
- Conditional Statements
- Built-in Functions
- Nested Dictionaries

## Expected Results

| Student | Average | Status |
|---|---:|---|
| Alex | 90 | Excellent |
| Sara | 80 | Very Good |
| Omar | 45 | Fail |

## Key Takeaways

- *args collects variable positional arguments.
- **kwargs collects variable keyword arguments.
- Parameters after *args are keyword-only.
- Function signatures determine how arguments are assigned.
- Input validation protects calculations.
- Dictionaries can organize complex function results.