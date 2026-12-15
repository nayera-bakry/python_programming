def analyze_student(name, *scores, **details):

    # Validate student name
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Student name must be a non-empty string.")

    # Validate that at least one score exists
    if not scores:
        raise ValueError("At least one score is required.")

    # Validate each score
    for score in scores:

        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise TypeError("All scores must be numeric.")

        if not 0 <= score <= 100:
            raise ValueError("Scores must be between 0 and 100.")

    # Calculate statistics
    total = sum(scores)
    average = total / len(scores)
    highest = max(scores)
    lowest = min(scores)

    # Build the result
    return {
        "student_name": name.strip(),
        "number_of_subjects": len(scores),
        "total_score": total,
        "average_score": average,
        "highest_score": highest,
        "lowest_score": lowest,
        "additional_details": details
    }


# Example 1: Positional Arguments
student_1 = analyze_student(
    "Alex",
    90,
    85,
    95,
    88
)


# Example 2: Using Keyword Arguments
student_2 = analyze_student(
    "Sara",
    92,
    89,
    96,
    university="Cairo University",
    major="Computer Science"
)


# Example 3: Different Number of Scores and Details
student_3 = analyze_student(
    "Omar",
    75,
    80,
    level="Beginner",
    department="Mathematics"
)


print(student_1)
print(student_2)
print(student_3)