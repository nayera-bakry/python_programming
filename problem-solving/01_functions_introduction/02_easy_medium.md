# Problem 02: Greet Multiple Users

## 1. Problem Information

- Difficulty: Easy–Medium
- Topic: Functions, Parameters, Arguments, and F-Strings
- Programming Language: Python

## 2. Problem Statement

Write a Python function named greet that accepts a person's
name as a parameter and prints a personalized greeting.

Call the function three times using three different names.

## 3. Requirements

1. Define a function named greet.
2. The function must accept one parameter called name.
3. Use an f-string to display the person's name.
4. Call the function with three different arguments.

## 4. Expected Output

Hello, ahmed!
Hello, sara!
Hello, mahmoud!

## 5. Solution

`python
def greet(name):
    print(f"Hello, {name}!")

greet("ahmed")
greet("sara")
greet("mahmoud")s