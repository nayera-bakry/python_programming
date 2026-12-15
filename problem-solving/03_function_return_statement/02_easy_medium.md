# Problem 02 — Number Analyzer

## Difficulty
Easy–Medium

## Topic
Python Functions — Return Statement

## Problem Statement

Write a Python function that analyzes a given integer
and returns a dictionary containing information about it.

The function should determine:
- Whether the number is positive, negative, or zero.
- Whether the number is even or odd.

## Function Name

analyze_number

## Function Signature

analyze_number(number)

## Requirements

1. Define a function named analyze_number.
2. Accept one parameter named number.
3. Determine the sign of the number.
4. Determine whether the number is even or odd.
5. Return all results inside a dictionary.
6. Do not print results inside the function.
7. The returned dictionary must be usable outside the function.

## Expected Output

Input:

analyze_number(10)

Expected result:

{
    "number": 10,
    "sign": "Positive",
    "parity": "Even"
}

Input:

analyze_number(-7)

Expected result:

{
    "number": -7,
    "sign": "Negative",
    "parity": "Odd"
}

Input:

analyze_number(0)

Expected result:

{
    "number": 0,
    "sign": "Zero",
    "parity": "Even"
}

## Test Cases

| Input | Sign | Parity |
|---:|---|---|
| 10 | Positive | Even |
| 7 | Positive | Odd |
| -8 | Negative | Even |
| -7 | Negative | Odd |
| 0 | Zero | Even |

## Concepts Practiced

- Function Definition
- Parameters and Arguments
- Return Statement
- Returning a Dictionary
- Conditional Statements
- Modulo Operator
- Boolean Expressions

## Validation Requirements

For this exercise, the function should accept integers only.

Boolean values should not be accepted as integers.

Invalid inputs should raise TypeError.

## Learning Questions

1. Why does the function return a dictionary?
2. Why is zero considered even?
3. How does the modulo operator determine parity?
4. Why is returning a dictionary more readable than returning several unrelated values?
5. Why should validation happen before the calculations?