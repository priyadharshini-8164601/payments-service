def calculate_final_amount(amount, discount=0):

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    if discount < 0 or discount > amount:
        raise ValueError("Invalid discount")

    return amount - discount