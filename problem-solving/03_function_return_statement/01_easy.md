# Problem 01 — Temperature Converter

## Difficulty
Easy

## Topic
Python Functions — Return Statement

## Problem Statement

Write a Python function that converts a temperature
from Celsius to Fahrenheit.

The function must receive a temperature in Celsius
and return the converted temperature in Fahrenheit.

## Function Name

celsius_to_fahrenheit

## Requirements

1. Define a function named celsius_to_fahrenheit.
2. The function must accept one parameter named celsius.
3. Calculate the Fahrenheit temperature.
4. Return the result using the return statement.
5. Do not use print() inside the function.
6. The returned value must be usable in other calculations.

## Conversion Formula

Fahrenheit = (Celsius * 9 / 5) + 32

## Expected Results

| Celsius | Fahrenheit |
|---:|---:|
| 0 | 32 |
| 100 | 212 |
| -40 | -40 |
| 25 | 77 |

## Concepts Practiced

- Function Definition
- Parameters and Arguments
- Arithmetic Operations
- Return Statement
- Return vs Print
- Function Calls
- Reusing Returned Values

## Edge Cases

- Zero temperature.
- Negative temperature.
- High temperature.
- Floating-point temperature.

## Learning Questions

1. Why should this function use return instead of print?
2. Why should the temperature be passed as a parameter?
3. What is the difference between calculating a value and returning it?
4. Can the returned value be stored in a variable?
5. Can the returned value be used in another calculation?