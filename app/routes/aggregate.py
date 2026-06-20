from flask import Blueprint, jsonify
from sqlalchemy import func

from app.extensions import db
from app.models import Product, Brand, Category
from app.schemas.aggregate import (
    products_full_info_schema,
    product_stats_schema,
)

aggregate_bp = Blueprint("aggregate", __name__)


@aggregate_bp.route("/all/", methods=["GET"])
def get_all_products_full_info():
    query = (
        db.session.query(
            Product.product_id,
            Product.product_name,
            Brand.name.label("brand"),
            Category.name.label("category"),
            Product.cocoa_percent,
            Product.weight_g,
        )
        .join(Product.brand)
        .join(Product.category)
    )

    results = query.all()
    keys = query.statement.columns.keys()

    data = [
        {field: value for field, value in zip(keys, row)}
        for row in results
    ]

    return jsonify({
        "success": True,
        "products": products_full_info_schema.dump(data)
    }), 200


@aggregate_bp.route("/brand/", methods=["GET"])
def stats_by_brand():
    query = (
        db.session.query(
            Brand.brand_id.label("id"),
            Brand.name.label("name"),
            func.min(Product.weight_g).label("min_value"),
            func.max(Product.weight_g).label("max_value"),
            func.round(func.avg(Product.weight_g), 2).label("avg_value"),
        )
        .join(Brand.products)
        .group_by(Brand.brand_id, Brand.name)
    )

    results = query.all()
    keys = query.statement.columns.keys()

    data = [
        {field: value for field, value in zip(keys, row)}
        for row in results
    ]

    return jsonify({
        "success": True,
        "stat": product_stats_schema.dump(data)
    }), 200


@aggregate_bp.route("/category/", methods=["GET"])
def stats_by_category():
    query = (
        db.session.query(
            Category.category_id.label("id"),
            Category.name.label("name"),
            func.min(Product.weight_g).label("min_value"),
            func.max(Product.weight_g).label("max_value"),
            func.round(func.avg(Product.weight_g), 2).label("avg_value"),
        )
        .join(Category.products)
        .group_by(Category.category_id, Category.name)
    )

    results = query.all()
    keys = query.statement.columns.keys()

    data = [
        {field: value for field, value in zip(keys, row)}
        for row in results
    ]

    return jsonify({
        "success": True,
        "stat": product_stats_schema.dump(data)
    }), 200


@aggregate_bp.route("/cocoa/", methods=["GET"])
def stats_by_cocoa_percent():
    query = (
        db.session.query(
            Product.cocoa_percent.label("id"),
            Product.cocoa_percent.label("name"),
            func.min(Product.weight_g).label("min_value"),
            func.max(Product.weight_g).label("max_value"),
            func.round(func.avg(Product.weight_g), 2).label("avg_value"),
        )
        .group_by(Product.cocoa_percent)
        .order_by(Product.cocoa_percent)
    )

    results = query.all()
    keys = query.statement.columns.keys()

    data = [
        {field: value for field, value in zip(keys, row)}
        for row in results
    ]

    return jsonify({
        "success": True,
        "stat": product_stats_schema.dump(data)
    }), 200