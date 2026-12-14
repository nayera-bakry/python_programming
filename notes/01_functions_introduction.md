Python Functions — Introduction

1. What is a Function?

A function is a reusable block of code designed to perform a specific task.

Instead of writing the same code repeatedly, we can define a function once and call it whenever we need it.

2. Function Definition

We use the "def" keyword to define a function in Python.

Example:

def greet():
    print("Hello!")

Explanation

- "def": A keyword used to define a function.
- "greet": The function name.
- "()": Parentheses used for function parameters.
- ":": Marks the beginning of the function body.
- "print("Hello!")": The instruction inside the function.

3. Function Call

Defining a function does not execute its code.

To execute the function, we must call it using its name followed by parentheses.

def greet():
    print("Hello!")

greet()

Output:

Hello!

4. Function Definition vs. Function Call

Function Definition| Function Call
Creates a function.| Executes a function.
Uses the "def" keyword.| Uses the function name and parentheses.
Does not execute the function body immediately.| Executes the function body.

5. Indentation in Python

Indentation refers to the spaces at the beginning of a line of code.

Python uses indentation to identify code blocks.

Example:

def greet():
    print("Hello!")
    print("Welcome!")

greet()

The two "print()" statements belong to the function because they are indented.

The "greet()" call is outside the function because it starts at the beginning of the line.

6. Function Execution Order

Python executes function calls in the order they appear in the program.

Example:

def first():
    print("A")

def second():
    print("B")

second()
first()
second()

Output:

B
A
B

Important: The order of function calls determines the execution order, not simply the order in which functions are defined.

7. Key Takeaways

- A function is a reusable block of code.
- "def" defines a function.
- Calling a function executes its body.
- Indentation determines which statements belong to a function.
- A function can be called multiple times.
- Python follows the order of function calls.

8. Questions to Review

1. What is a function?
2. What is the difference between defining and calling a function?
3. Why is indentation important in Python?
4. Does defining a function execute its body?
5. What determines the order in which functions execute?