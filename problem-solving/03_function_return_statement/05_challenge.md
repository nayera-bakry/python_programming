# Problem 05 — Advanced Sales Report Generator

## Difficulty
Challenge

## Topic
Python Functions — Return Statement and Function Composition

## Problem Statement

Build a small sales reporting system.

The system receives a collection of customer orders.
Each order contains a product name, quantity, and unit price.

The system must calculate the financial details
of each order, apply discounts and taxes, and
generate an overall sales report.

The solution must be divided into reusable functions.

## Required Functions

### 1. calculate_order_total(order)

Calculate the subtotal of one order.

Formula:

subtotal = quantity * unit_price

Return a dictionary containing:
- product_name
- quantity
- unit_price
- subtotal

### 2. calculate_discount(amount, discount_rate)

Calculate the discount amount.

Formula:

discount_amount = amount * discount_rate / 100

Return the discount amount.

### 3. calculate_tax(amount, tax_rate)

Calculate the tax amount.

Formula:

tax_amount = amount * tax_rate / 100

Return the tax amount.

### 4. generate_sales_report(
    orders,
    discount_rate=0,
    tax_rate=14
)

Generate the complete sales report.

This function must use the three helper functions
instead of repeating their calculations.

## Order Data Structure

Each order must be a dictionary:

{
    "product_name": "Laptop",
    "quantity": 2,
    "unit_price": 1000
}

## Example Input

orders = [
    {
        "product_name": "Laptop",
        "quantity": 2,
        "unit_price": 1000
    },
    {
        "product_name": "Mouse",
        "quantity": 3,
        "unit_price": 200
    },
    {
        "product_name": "Keyboard",
        "quantity": 1,
        "unit_price": 500
    }
]

discount_rate = 10
tax_rate = 14

## Financial Calculation Rules

For each order:

1. Calculate subtotal.
2. Calculate discount amount.
3. Subtract discount from subtotal.
4. Calculate tax on the discounted amount.
5. Add tax to obtain the final order total.

Formulas:

subtotal = quantity * unit_price

discount_amount = subtotal * discount_rate / 100

taxable_amount = subtotal - discount_amount

tax_amount = taxable_amount * tax_rate / 100

final_order_total = taxable_amount + tax_amount

## Overall Report Requirements

The final report must contain:

- order_count
- total_before_discount
- total_discount
- taxable_total
- total_tax
- final_revenue
- highest_order
- lowest_order
- average_order_value

## Validation Requirements

1. orders must be a list.
2. Each order must be a dictionary.
3. Each order must contain all required keys.
4. product_name must be a non-empty string.
5. quantity must be a positive integer.
6. unit_price must be a non-negative number.
7. Boolean values must not be accepted as numbers.
8. discount_rate must be between 0 and 100.
9. tax_rate must be between 0 and 100.
10. An empty orders list must return None.
11. Invalid types must raise TypeError.
12. Invalid numeric ranges must raise ValueError.

## Important Design Requirements

- Use Function Composition.
- Keep each function responsible for one task.
- Return calculation results instead of printing them.
- Do not modify the original orders list.
- Avoid repeating calculation logic.
- Validate inputs before performing calculations.

## Concepts Practiced

- Function Composition
- Return Statement
- Returning Dictionaries
- Returning Numeric Values
- Multiple Function Calls
- Input Validation
- Lists and Dictionaries
- Data Processing
- Reusable Functions
- Problem Decomposition

## Learning Questions

1. Why should each calculation have its own function?
2. Why does calculate_order_total return a dictionary?
3. Why do calculate_discount and calculate_tax return numbers?
4. How does generate_sales_report use the helper functions?
5. Why should validation happen before processing?
6. What is the difference between total_before_discount and final_revenue?
7. How should the program handle an empty orders list?
8. Why should the original orders list remain unchanged?
9. How does Function Composition improve maintainability?