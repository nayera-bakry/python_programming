# ==========================================
# Problem 04 — Student Grade Report
# Module 03: Function Return Statement
# ==========================================


def generate_grade_report(name, *scores, passing_score=50):
    """
    Generate a student's academic performance report.

    Parameters:
        name: Student's name.
        *scores: An arbitrary number of scores.
        passing_score: Minimum passing score.
                       Must be between 0 and 70.

    Returns:
        A dictionary containing student statistics
        and academic status.

    Raises:
        TypeError: If an input has an invalid type.

        ValueError: If a value is outside its
                    permitted range.
    """

    # TODO 1: Validate the student's name

    # TODO 2: Check that at least one score exists

    # TODO 3: Validate passing_score type and range

    # TODO 4: Validate every score

    # TODO 5: Calculate total and average

    # TODO 6: Find highest and lowest scores

    # TODO 7: Determine academic status

    # TODO 8: Build and return the report dictionary

    pass


# ==========================================
# Function Calls and Testing
# ==========================================

# TODO: Test Excellent student

# TODO: Test Very Good student

# TODO: Test Good student

# TODO: Test Pass student

# TODO: Test Fail student

# TODO: Test passing_score = 85

# TODO: Test invalid scores and missing scores