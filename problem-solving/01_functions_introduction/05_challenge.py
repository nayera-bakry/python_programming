def analyze_grades(grades):
    if len(grades) == 0:
        return "No grades available"
    average = sum(grades) / len(grades)
    highest = max(grades)
    lowest = min(grades)
    if average >= 90:
        status = "Excellent"
    elif average >= 80:
        status = "Very Good"
    elif average >= 70:
        status = "Good"
    elif average >= 50:
        status = "Pass"
    else:
        status = "Fail"

    return {
        "average": average,
        "highest": highest,
        "lowest": lowest,
        "status": status
    }


student_result = analyze_grades([95, 85, 90, 100])

print(student_result)