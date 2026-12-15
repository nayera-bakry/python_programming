# Problem 03 — Shopping Statistics Calculator

## Difficulty
Medium

## Topic
Python Functions — Return Statement

## Problem Statement

You are building a shopping application.

The application receives a list of product prices.

Write a Python function that analyzes the prices and
returns a dictionary containing statistical information
about the products.

## Function Name

calculate_price_statistics

## Function Signature

calculate_price_statistics(prices)

## Requirements

1. Define a function named calculate_price_statistics.
2. Accept one parameter named prices.
3. The parameter must contain a list of product prices.
4. Calculate the total price.
5. Calculate the average price.
6. Find the highest price.
7. Find the lowest price.
8. Calculate the number of products.
9. Return all results inside a dictionary.
10. Do not print inside the function.
11. Do not modify the original input list.

## Expected Output

Input:

[100, 200, 300]

Expected result:

{
    "total": 600,
    "average": 200.0,
    "highest": 300,
    "lowest": 100,
    "number_of_products": 3
}

## Additional Test Cases

Input:
[50]

Expected:
- total = 50
- average = 50
- highest = 50
- lowest = 50
- number_of_products = 1

Input:
[0, 0, 0]

Expected:
- total = 0
- average = 0
- highest = 0
- lowest = 0
- number_of_products = 3

Input:
[]

Expected:
Return None.

## Validation Requirements

1. The input must be a list.
2. The list must contain numeric prices.
3. Boolean values must not be accepted as prices.
4. Prices must not be negative.
5. An empty list should return None.
6. Invalid input types should raise TypeError.
7. Negative prices should raise ValueError.

## Concepts Practiced

- Return Statement
- Returning Dictionaries
- Built-in Functions: sum(), len(), max(), min()
- Lists
- Conditional Statements
- Input Validation
- Early Return
- Data Processing
- Preserving Original Data

## Learning Questions

1. Why do we need to check whether the list is empty?
2. Why does calculating the average require len()?
3. Why should the function return None for an empty list?
4. Why should the original list remain unchanged?
5. What is the difference between an empty list and a list containing zeros?
6. Why should Boolean values be rejected even though bool is related to int?