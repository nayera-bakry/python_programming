# Problem 02: Calculate Order Total

## Difficulty
Easy-Medium

## Problem Description
Create a function called calculate_order_total that calculates
the subtotal, discount amount, and final order total.

## Parameters
- product_name: Product name.
- quantity: Number of items.
- unit_price: Price per item.
- discount: Discount percentage (default = 0).

## Requirements
1. Use multiple parameters.
2. Use a default parameter.
3. Use positional arguments.
4. Use keyword arguments.
5. Mix positional and keyword arguments.
6. Return the results using a dictionary.

## Concepts Practiced
- Function Parameters
- Positional Arguments
- Keyword Arguments
- Default Parameters
- Mixing Arguments
- Return Statement
- Dictionaries

## Solution

def calculate_order_total(
    product_name,
    quantity,
    unit_price,
    discount=0
):
    subtotal = quantity * unit_price
    discount_amount = subtotal * (discount / 100)
    final_total = subtotal - discount_amount

    return {
        "product_name": product_name,
        "subtotal": subtotal,
        "discount_amount": discount_amount,
        "final_total": final_total
    }
## Expected Results

- Book: Final Total = 300
- Laptop: Final Total = 450
- Notebook: Final Total = 320

## Key Takeaways
- Default parameters can simplify function calls.
- Functions can return dictionaries.
- Positional and keyword arguments can be combined.
- Return values can be stored and reused.