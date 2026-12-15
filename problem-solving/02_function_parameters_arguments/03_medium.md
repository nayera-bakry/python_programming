# Problem 03: Employee Salary Calculator

## Difficulty
Medium

## Problem Description
Create a function that calculates an employee's net salary
after adding overtime payment and deducting tax.

## Parameters

| Parameter | Description | Default |
|---|---|---|
| employee_name | Employee name | Required |
| basic_salary | Basic salary | Required |
| overtime_hours | Overtime hours | 0 |
| hourly_rate | Overtime hourly rate | 0 |
| tax_rate | Tax percentage | 10 |

## Requirements
1. Use multiple parameters.
2. Use default parameters.
3. Support positional and keyword arguments.
4. Validate input types and values.
5. Calculate overtime payment.
6. Calculate gross salary.
7. Calculate tax amount.
8. Calculate net salary.
9. Return the results in a dictionary.

## Formulas

Overtime Payment = Overtime Hours * Hourly Rate

Gross Salary = Basic Salary + Overtime Payment

Tax Amount = Gross Salary * (Tax Rate / 100)

Net Salary = Gross Salary - Tax Amount

## Concepts Practiced
- Function Parameters
- Positional Arguments
- Keyword Arguments
- Default Parameters
- Dictionaries
- For Loops
- Type Checking
- Exceptions
- Return Statement

## Expected Results

Employee 1:
- Overtime Payment: 500
- Gross Salary: 10500
- Tax Amount: 1050
- Net Salary: 9450

Employee 2:
- Overtime Payment: 600
- Gross Salary: 12600
- Tax Amount: 1890
- Net Salary: 10710

Employee 3:
- Overtime Payment: 0
- Gross Salary: 8000
- Tax Amount: 800
- Net Salary: 7200

## Key Takeaways
- Input validation prevents invalid data from being processed.
- TypeError and ValueError represent different kinds of problems.
- Dictionaries can organize multiple returned values.
- Default parameters simplify function calls.