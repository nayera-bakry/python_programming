Problem 01: Define and Call a Function

Difficulty: Easy

Topic: Function Definition and Function Call

1. Problem Statement

Write a Python function named "greet" that prints the following message:

"Welcome to Python!"

Call the function three times.

2. Requirements

1. Define a function named "greet".
2. Use the "print()" function to display the message.
3. Call the function three separate times.
4. Observe the program output.

3. Expected Output

Welcome to Python!
Welcome to Python!
Welcome to Python!

4. Solution

def greet():
    print("Welcome to Python!")

greet()
greet()
greet()

5. Code Explanation

Function Definition:

"def greet():"

- "def" is the Python keyword used to define a function.
- "greet" is the function name.
- "()" contains the function parameters, if any.
- ":" marks the beginning of the function body.

Function Body:

"print("Welcome to Python!")"

This instruction belongs to the function because it is indented.

Function Calls:

greet()
greet()
greet()

Each call executes the function body once.

Since the function is called three times, the message is printed three times.

6. Test Cases

Test| Action| Expected Result
TC01| Call "greet()" once| One message
TC02| Call "greet()" twice| Two messages
TC03| Call "greet()" three times| Three messages

7. Common Mistakes

- Forgetting the colon after the function definition.
- Incorrect indentation inside the function.
- Defining the function but forgetting to call it.
- Accidentally placing the function call inside its own body.

8. Key Takeaways

- A function is a reusable block of code.
- "def" defines a function.
- A function call executes its instructions.
- Indentation determines which statements belong to the function.
- A function can be called multiple times.