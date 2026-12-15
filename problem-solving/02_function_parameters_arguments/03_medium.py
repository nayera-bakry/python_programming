def calculate_employee_salary(
    employee_name,
    basic_salary,
    overtime_hours=0,
    hourly_rate=0,
    tax_rate=10
):
    # Validate employee name
    if not isinstance(employee_name, str) or not employee_name.strip():
        raise ValueError("Employee name must be a non-empty string.")

    # Validate numeric inputs
    numeric_values = {
        "basic_salary": basic_salary,
        "overtime_hours": overtime_hours,
        "hourly_rate": hourly_rate,
        "tax_rate": tax_rate
    }

    for parameter, value in numeric_values.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{parameter} must be a number.")

    # Validate non-negative values
    if basic_salary < 0:
        raise ValueError("Basic salary cannot be negative.")

    if overtime_hours < 0:
        raise ValueError("Overtime hours cannot be negative.")

    if hourly_rate < 0:
        raise ValueError("Hourly rate cannot be negative.")

    # Validate tax rate
    if not 0 <= tax_rate <= 100:
        raise ValueError("Tax rate must be between 0 and 100.")

    # Calculate overtime payment
    overtime_payment = overtime_hours * hourly_rate

    # Calculate gross salary
    gross_salary = basic_salary + overtime_payment

    # Calculate tax amount
    tax_amount = gross_salary * (tax_rate / 100)

    # Calculate net salary
    net_salary = gross_salary - tax_amount

    return {
        "employee_name": employee_name.strip(),
        "basic_salary": basic_salary,
        "overtime_payment": overtime_payment,
        "gross_salary": gross_salary,
        "tax_amount": tax_amount,
        "net_salary": net_salary
    }


# Example 1: Positional Arguments
employee_1 = calculate_employee_salary(
    "Alex",
    10000,
    5,
    100,
    10
)

# Example 2: Keyword Arguments
employee_2 = calculate_employee_salary(
    employee_name="Sara",
    basic_salary=12000,
    overtime_hours=4,
    hourly_rate=150,
    tax_rate=15
)

# Example 3: Default Parameters
employee_3 = calculate_employee_salary(
    "Omar",
    8000
)


print(employee_1)
print(employee_2)
print(employee_3)