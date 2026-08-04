import csv
import io
import logging

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.models.product import Product


logger = logging.getLogger(__name__)


REQUIRED_COLUMN = {
    "sku",
    "name",
    "category",
    "price",
    "stock_quantity",
}


def import_products_from_csv(file, db:Session):
    """
    import product from csv.
    Returns:
    {
        "imported":int,
        "failed":int,
        "errors":[]
    }
    """
    imported = 0
    failed = 0
    errors = []

    products_to_save = []

    csv_skus = set()

    # Validation file

    if not file.filename:
        raise ValueError("Filename is missing")


    if not file.filename.lower().endswith(".csv"):
        raise ValueError("Only csv files are allowed")


    # Read file
    try:
        contents = file.file.read().decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("Csv must be utf-8 encode.")

    reader = csv.DictReader(io.StringIO(contents))


    # Validate headers

    if reader.fieldnames is None:
        raise ValueError("CSV file is empty")

    headers = {header.strip() for header in reader.fieldnames}

    missing = REQUIRED_COLUMN - headers

    if missing:
        raise ValueError(
            f"missing required column:{', '.join(sorted(missing))}"
        )

    # Process row
    for row_number, row in enumerate(reader, start=2):
        try:
            # Normalize Data
            sku = row.get("sku", "").strip()
            name = row.get("name", "").strip()
            category = row.get("category", "").strip()
            price_text = row.get("price", "").strip()
            stock_text = row.get("stock_quantity", "").strip()

            # Required Fields
            if not sku:
                raise ValueError("SKU is required.")

            if not name:
                raise ValueError("Name is required.")

            if not category:
                raise ValueError("Category is required.")

            if not price_text:
                raise ValueError("Price is required.")

            if not stock_text:
                raise ValueError("Stock quantity is required.")

            
            # Numeric Conversion
            try:
                price = float(price_text)
            except ValueError:
                raise ValueError("Price must be a valid number.")

            try:
                stock = int(stock_text)
            except ValueError:
                raise ValueError("Stock quantity must be an integer.")

            # Business Validation
            if price <= 0:
                raise ValueError("Price must be greater than zero.")

            if stock < 0:
                raise ValueError("Stock quantity cannot be negative.")

            # Duplicate inside CSV
            if sku in csv_skus:
                raise ValueError("Duplicate SKU found in CSV.")

            csv_skus.add(sku)

            # Duplicate in Database
            existing = (
                db.query(Product)
                .filter(Product.sku == sku)
                .first()
            )

            if existing:
                raise ValueError("SKU already exists.")

            # Create Product
            product = Product(
                sku=sku,
                name=name,
                category=category,
                price=price,
                stock_quantity=stock,
            )

            products_to_save.append(product)

            imported += 1

        except ValueError as e:

            failed += 1

            errors.append(
                {
                    "row": row_number,
                    "sku": row.get("sku"),
                    "reason": str(e),
                }
            )

    # Save All Products
    try:
        if products_to_save:
            db.add_all(products_to_save)
            db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        logger.exception("Database Error")
        raise RuntimeError(
            "Database error occurred while importing products."
        ) from e

    # Response
    return {
        "imported": imported,
        "failed": failed,
        "errors": errors,
    }


