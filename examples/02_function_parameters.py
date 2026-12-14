# Example 1: Multiple Parameters

def introduce(name, age):
    print(f"My name is {name}.")
    print(f"I am {age} years old.")


introduce("Alex", 24)


# Example 2: Positional Arguments

def describe_person(name, age, country):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Country: {country}")


describe_person("Sara", 25, "Egypt")

# Example 3: Keyword Arguments

def describe_person(name, age, country):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Country: {country}")


describe_person(
    age=25,
    country="Egypt",
    name="Sara"
)
describe_person("Sara", 25, "Egypt") 
 # Positional
describe_person(age=25, country="Egypt", name="Sara") 
 # Keyword

 # Example 4: Default Parameters

def greet_person(name, country="Egypt"):
    print(f"Name: {name}")
    print(f"Country: {country}")


greet_person("Alex")
greet_person("Sara", "Jordan")
greet_person("Omar", "Saudi Arabia")

# Example 5: Mixing Positional and Keyword Arguments

def student_info(name, age, university):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"University: {university}")


student_info("Alex", age=24, university="Cairo University")