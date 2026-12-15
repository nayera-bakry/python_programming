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


# Example 1: Positional Arguments
order1 = calculate_order_total("Book", 3, 100)

# Example 2: Keyword Arguments
order2 = calculate_order_total(
    product_name="Laptop",
    quantity=2,
    unit_price=250,
    discount=10
)

# Example 3: Mixing Positional and Keyword Arguments
order3 = calculate_order_total(
    "Notebook",
    5,
    unit_price=80,
    discount=20
)


print(order1)
print(order2)
print(order3)