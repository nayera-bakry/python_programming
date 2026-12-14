# Function Parameters and Arguments

## 1. Multiple Parameters

A function can accept more than one parameter.

### Example

`python
def introduce(name, age):
    print(f"My name is {name}.")
    print(f"I am {age} years old.")


introduce("Alex", 24)s

## 2. Positional Arguments

Positional arguments are assigned to parameters based on their position (order) in the function call.

### Example

`python
def introduce(name, age):
    print(f"My name is {name}.")
    print(f"I am {age} years old.")


introduce("Alex", 24)

## 3. Keyword Arguments

Keyword arguments are arguments passed to a function using the parameter names.

They allow us to specify which value belongs to which parameter.

### Example

def introduce(name, age, country):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Country: {country}")


introduce(age=25, country="Egypt", name="Sara")
### Explanation

- name="Sara" assigns "Sara" to the name parameter.
- age=25 assigns 25 to the age parameter.
- country="Egypt" assigns "Egypt" to the country parameter.
- We can change the order because each argument explicitly identifies its parameter.

### Expected Output

Name: Sara
Age: 25
Country: Egypt
### Key Takeaway

Keyword arguments make function calls clearer and allow arguments to be passed in a different order.

## 4. Default Parameters

Default parameters are parameters that have predefined values.

If an argument is not provided for a parameter with a default value, Python uses the default value.

### Example

def greet(name, country="Egypt"):
    print(f"My name is {name}.")
    print(f"I am from {country}.")


greet("Alex")
greet("Sara", "Jordan")
### Explanation

- name is a required parameter.
- country is a parameter with a default value.
- If the caller does not provide country, Python uses "Egypt".
- If the caller provides another country, that value replaces the default.

### Important Rule

Parameters without default values must come before parameters with default values.

Correct:

def greet(name, country="Egypt"):
    pass
Incorrect:

def greet(country="Egypt", name):
    pass
### Key Takeaway

Default parameters make functions more flexible and reduce the need to provide repeated values.

## 5. Mixing Positional and Keyword Arguments

Python allows us to combine positional and keyword arguments in the same function call.

### Example

def student_info(name, age, university):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"University: {university}")


student_info("Alex", age=24, university="Cairo University")
### Explanation

- "Alex" is passed as a positional argument.
- age=24 is passed as a keyword argument.
- university="Cairo University" is passed as a keyword argument.

### Important Rules

1. Positional arguments must come before keyword arguments.
2. A parameter cannot receive multiple values in the same function call.
3. Keyword arguments identify parameters by their names.

### Incorrect Example

student_info(name="Alex", 24, university="Cairo University")
This raises a SyntaxError because a positional argument follows a keyword argument.

### Another Incorrect Example

student_info("Alex", name="Sara", age=24, university="Cairo University")
This raises a TypeError because name receives multiple values.

### Key Takeaway

Combining positional and keyword arguments can make function calls both concise and readable, as long as the ordering rules are followed.

## 6. Common Errors

### 1. Missing Required Argument

Occurs when a required parameter does not receive a value.

def introduce(name, age):
    print(name, age)

introduce("Alex")
Error: TypeError

Solution:

introduce("Alex", 24)
### 2. Too Many Arguments

Occurs when more arguments are passed than the function accepts.

def greet(name):
    print(name)

greet("Alex", 24)
Error: TypeError

Solution:

greet("Alex")
### 3. Multiple Values for One Argument

Occurs when the same parameter receives more than one value.

def introduce(name, age):
    print(name, age)

introduce("Alex", name="Sara", age=24)
Error: TypeError

Solution:

introduce(name="Sara", age=24)
### 4. Positional Argument Follows Keyword Argument

Occurs when a positional argument is placed after a keyword argument.

def calculate(x, y):
    return x + y

calculate(x=10, 20)
Error: SyntaxError

Solution:

calculate(10, y=20)
### Key Takeaway

Understanding function argument rules helps prevent common TypeError and SyntaxError exceptions.