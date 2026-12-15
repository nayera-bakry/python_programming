# ==========================================
# Problem 05 — Advanced Sales Report Generator
# Module 03: Function Return Statement
# ==========================================


def calculate_order_total(order):
    """
    Calculate the subtotal of one order.

    Returns:
        A dictionary containing order details
        and its subtotal.
    """

    # TODO 1: Validate the order dictionary

    # TODO 2: Validate required keys

    # TODO 3: Validate product name

    # TODO 4: Validate quantity and unit price

    # TODO 5: Calculate subtotal

    # TODO 6: Return order details

    pass


def calculate_discount(amount, discount_rate):
    """
    Calculate and return the discount amount.
    """

    # TODO: Validate inputs and calculate discount

    pass


def calculate_tax(amount, tax_rate):
    """
    Calculate and return the tax amount.
    """

    # TODO: Validate inputs and calculate tax

    pass


def generate_sales_report(
    orders,
    discount_rate=0,
    tax_rate=14
):
    """
    Generate a complete sales report.

    Returns:
        A dictionary containing overall sales statistics.

        Returns None if orders is empty.
    """

    # TODO 1: Validate the orders list

    # TODO 2: Handle an empty list

    # TODO 3: Validate discount_rate and tax_rate

    # TODO 4: Process each order using calculate_order_total

    # TODO 5: Calculate discounts using calculate_discount

    # TODO 6: Calculate taxes using calculate_tax

    # TODO 7: Collect each final order total

    # TODO 8: Calculate overall sales statistics

    # TODO 9: Return the final report dictionary

    pass


# ==========================================
# Function Calls and Testing
# ==========================================

sample_orders = [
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


# TODO: Generate the sales report

# TODO: Print the returned report outside the function

# TODO: Test an empty order list

# TODO: Test invalid order data

# TODO: Test different discount and tax rates