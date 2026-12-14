# Problem 03: Number Classification

## 1. Problem Information

- Difficulty: Medium
- Topic: Functions, Parameters, Conditional Statements, Return Values
- Language: Python

## 2. Problem Statement

Write a function named classify_number that accepts a number
and returns whether it is Positive, Negative, or Zero.

## 3. Requirements

1. Define a function named classify_number.
2. Accept one parameter called number.
3. Use if, elif, and else.
4. Return the classification.
5. Call the function with different numbers.
6. Display the returned results.

## 4. Expected Output

Positive
Negative
Zero

## 5. Solution

`python
def classify_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

result1 = classify_number(10)
result2 = classify_number(-5)
result3 = classify_number(0)

print(result1)
print(result2)
print(result3)