import csv
from datetime import datetime
from pathlib import Path

from .extensions import db
from .models import Brand, Category, Customer, Product, Sale, Store, StoreType

DATA_DIR = Path(__file__).resolve().parent / "data"


def _csv_reader(filename):
    with open(DATA_DIR / filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        reader.fieldnames = [field.strip().strip('"') for field in reader.fieldnames]
        for row in reader:
            yield {key.strip().strip('"'): value.strip().strip('"') for key, value in row.items()}


def _bulk_insert(model, rows, chunk_size=5000):
    chunk = []

    for row in rows:
        chunk.append(row)
        if len(chunk) == chunk_size:
            db.session.bulk_insert_mappings(model, chunk)
            db.session.commit()
            chunk.clear()

    if chunk:
        db.session.bulk_insert_mappings(model, chunk)
        db.session.commit()


def brand_upload():
    if Brand.query.first():
        return

    for row in _csv_reader("brand.csv"):
        db.session.add(Brand(brand_id=int(row["brand_id"]), name=row["name"]))
    db.session.commit()


def category_upload():
    if Category.query.first():
        return

    for row in _csv_reader("category.csv"):
        db.session.add(Category(category_id=int(row["category_id"]), name=row["name"]))
    db.session.commit()


def store_type_upload():
    if StoreType.query.first():
        return

    for row in _csv_reader("store_type.csv"):
        db.session.add(StoreType(type_id=int(row["type_id"]), name=row["name"]))
    db.session.commit()


def product_upload():
    if Product.query.first():
        return

    for row in _csv_reader("products.csv"):
        db.session.add(
            Product(
                product_id=int(row["product_id"]),
                product_name=row["product_name"],
                brand_id=int(row["brand_id"]),
                category_id=int(row["category_id"]),
                cocoa_percent=int(row["cocoa_percent"]) if row["cocoa_percent"] else None,
                weight_g=int(row["weight_g"]) if row["weight_g"] else None,
            )
        )
    db.session.commit()


def store_upload():
    if Store.query.first():
        return

    for row in _csv_reader("stores.csv"):
        db.session.add(
            Store(
                store_id=int(row["store_id"]),
                store_name=row["store_name"],
                city=row["city"],
                country=row["country"],
                type_id=int(row["type_id"]),
            )
        )
    db.session.commit()


def customer_upload():
    if Customer.query.first():
        return

    _bulk_insert(
        Customer,
        (
            {
                "customer_id": int(row["customer_id"]),
                "age": int(row["age"]) if row["age"] else None,
                "gender": row["gender"],
                "loyalty_member": bool(int(row["loyalty_member"])),
                "join_date": datetime.strptime(row["join_date"], "%Y-%m-%d").date() if row["join_date"] else None,
            }
            for row in _csv_reader("customers.csv")
        ),
    )


def sale_upload():
    if Sale.query.first():
        return

    _bulk_insert(
        Sale,
        (
            {
                "order_id": int(row["order_id"]),
                "order_date": datetime.strptime(row["order_date"], "%Y-%m-%d").date(),
                "product_id": int(row["product_id"]),
                "store_id": int(row["store_id"]),
                "customer_id": int(row["customer_id"]),
                "quantity": int(row["quantity"]),
                "unit_price": float(row["unit_price"]),
                "discount": float(row["discount"]),
                "revenue": float(row["revenue"]),
                "cost": float(row["cost"]),
                "profit": float(row["profit"]),
            }
            for row in _csv_reader("sales.csv")
        ),
    )
