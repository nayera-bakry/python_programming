# Problem 01: Personal Information

## Difficulty
Easy

## Problem Description
Create a function called display_person_info that accepts three parameters:
- name
- age
- country (default value: "Egypt")

The function should display the person's information.

## Requirements
1. Use multiple parameters.
2. Use a default parameter.
3. Call the function using positional arguments.
4. Call the function using keyword arguments.
5. Call the function without providing the country.

## Concepts Practiced
- Multiple Parameters
- Positional Arguments
- Keyword Arguments
- Default Parameters

## Solution

def display_person_info(name, age, country="Egypt"):
    print("--- Person Information ---")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Country: {country}")
    print()


display_person_info("Alex", 24)

display_person_info(
    name="Sara",
    age=22,
    country="Jordan"
)

display_person_info("Omar", 30)
## Expected Output

--- Person Information ---
Name: Alex
Age: 24
Country: Egypt

--- Person Information ---
Name: Sara
Age: 22
Country: Jordan

--- Person Information ---
Name: Omar
Age: 30
Country: Egypt
## Key Takeaways
- A function can accept multiple parameters.
- Positional arguments depend on their order.
- Keyword arguments identify parameters by name.
- Default parameters provide fallback values.