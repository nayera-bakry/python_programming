# Problem 04 — Student Grade Report

## Difficulty
Medium–Hard

## Topic
Python Functions — Return Statement

## Problem Statement

Build a function that generates a performance report
for a student based on an arbitrary number of scores.

The function should calculate statistical information,
determine the student's academic status, and return
a complete report as a dictionary.

## Function Name

generate_grade_report

## Function Signature

generate_grade_report(name, *scores, passing_score=50)

## Parameters

- name: The student's name.
- *scores: An arbitrary number of student scores.
- passing_score: The minimum passing score.

Note:
passing_score is keyword-only because it appears
after *scores in the function signature.

## Requirements

1. Validate that the student's name is a non-empty string.
2. Require at least one score.
3. Accept numeric scores only.
4. Reject Boolean values.
5. Require every score to be between 0 and 100.
6. Validate the passing_score.
7. Calculate the total score.
8. Calculate the average score.
9. Find the highest score.
10. Find the lowest score.
11. Determine the student's academic status.
12. Return all results in a dictionary.
13. Do not print inside the function.

## Grade Classification

- Excellent: Average >= 90
- Very Good: Average >= 80
- Good: Average >= 70
- Pass: Average >= passing_score
- Fail: Average < passing_score

## Passing Score Rule

For this exercise, passing_score must be between 0 and 70.

This restriction prevents conflicts between the
passing threshold and the fixed grade categories.

## Expected Output

Input:

generate_grade_report(
    "Alex",
    95,
    90,
    91,
    passing_score=50
)

Expected result:

{
    "student_name": "Alex",
    "number_of_scores": 3,
    "scores": (95, 90, 91),
    "total": 276,
    "average": 92.0,
    "highest": 95,
    "lowest": 90,
    "passing_score": 50,
    "status": "Excellent"
}

## Additional Test Cases

1. Average = 85:
   Status = Very Good

2. Average = 75:
   Status = Good

3. Average = 60 and passing_score = 50:
   Status = Pass

4. Average = 40 and passing_score = 50:
   Status = Fail

5. passing_score = 85:
   Raise ValueError.

## Validation Requirements

- Invalid student name: TypeError or ValueError.
- No scores: ValueError.
- Invalid score type: TypeError.
- Score outside 0–100: ValueError.
- Invalid passing_score type: TypeError.
- passing_score outside 0–70: ValueError.

## Concepts Practiced

- *args
- Keyword-Only Parameters
- Return Statement
- Returning Dictionaries
- Tuple
- Input Validation
- Conditional Logic
- Statistics
- Function Design

## Learning Questions

1. Why do we use *scores?
2. Why is passing_score keyword-only?
3. Why do we validate the scores before calculating statistics?
4. Why is the scores collection returned as a tuple?
5. Why do we restrict passing_score to 0–70?
6. What happens if passing_score is 85?
7. Why should the function return a dictionary?