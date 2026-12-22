def check_permission(role):
    allowed_roles = ["owner", "agent"]

    if role.lower() in allowed_roles:
        return True
    return False


def validate_quantity(quantity):
    if not isinstance(quantity, int):
        raise ValueError("Quantity must be an integer")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative")

    return True


def update_stock(role, quantity):
    if not check_permission(role):
        raise PermissionError("Access denied")

    validate_quantity(quantity)

    return "Stock updated successfully"


# Example
print(update_stock("owner", 10))