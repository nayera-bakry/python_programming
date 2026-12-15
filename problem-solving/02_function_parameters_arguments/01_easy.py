def display_person_info(name, age, country="Egypt"):
    print("--- Person Information ---")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Country: {country}")
    print()


# Positional Arguments
display_person_info("Alex", 24)

# Keyword Arguments
display_person_info(
    name="Sara",
    age=22,
    country="Jordan"
)

# Default Parameter
display_person_info("Omar", 30)