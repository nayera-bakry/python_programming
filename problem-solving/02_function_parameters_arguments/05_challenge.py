def generate_student_report(
    name,
    *scores,
    passing_score=50,
    **details
):

    # 1. Validate student name
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Student name must be a non-empty string.")

    # 2. Validate passing score type
    if isinstance(passing_score, bool) or not isinstance(
        passing_score, (int, float)
    ):
        raise TypeError("Passing score must be numeric.")

    # 3. Validate passing score range
    if not 0 <= passing_score <= 100:
        raise ValueError("Passing score must be between 0 and 100.")

    # 4. Ensure that at least one score exists
    if not scores:
        raise ValueError("At least one score is required.")

    # 5. Validate all scores
    for score in scores:

        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise TypeError("All scores must be numeric.")

        if not 0 <= score <= 100:
            raise ValueError("Scores must be between 0 and 100.")

    # 6. Calculate statistics
    total = sum(scores)
    average = total / len(scores)
    highest = max(scores)
    lowest = min(scores)

    # 7. Determine student status
    if average >= 90:
        status = "Excellent"

    elif average >= 80:
        status = "Very Good"

    elif average >= 70:
        status = "Good"

    elif average >= passing_score:
        status = "Pass"

    else:
        status = "Fail"

    # 8. Generate student report
    return {
        "student_name": name.strip(),
        "number_of_subjects": len(scores),
        "scores": scores,
        "total_score": total,
        "average_score": round(average, 2),
        "highest_score": highest,
        "lowest_score": lowest,
        "passing_score": passing_score,
        "status": status,
        "additional_details": details
    }


# Example 1: Basic Student Report
student_1 = generate_student_report(
    "Alex",
    90,
    85,
    95,
    university="Cairo University",
    major="Computer Science"
)


# Example 2: Custom Passing Score
student_2 = generate_student_report(
    "Sara",
    70,
    80,
    75,
    90,
    85,
    passing_score=60,
    university="Ain Shams University",
    major="Statistics",
    level="Intermediate"
)


# Example 3: Different Number of Scores
student_3 = generate_student_report(
    "Omar",
    45,
    50,
    40,
    department="Mathematics"
)


print("Student 1:", student_1)
print("Student 2:", student_2)
print("Student 3:", student_3)