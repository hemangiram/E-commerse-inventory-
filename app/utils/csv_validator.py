def validate_product_row(row: dict):
    errors = []

    if not row.get("sku"):
        errors.append("Missing SKU")

    if not row.get("name"):
        errors.append("Missing name")

    try:
        price = float(row.get("price"))
        if price < 0:
            errors.append("Invalid price")
    except:
        errors.append("Invalid price")

    try:
        stock = int(row.get("stock_quantity"))
        if stock < 0:
            errors.append("Invalid stock quantity")
    except:
        errors.append("Invalid stock quantity")

    if errors:
        return False, errors

    return True, None