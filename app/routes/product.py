from flask import Blueprint, jsonify, request
from marshmallow import ValidationError

from app.extensions import db
from app.models import Product
from app.schemas.product import product_schema, products_schema

product_bp = Blueprint("product", __name__)


@product_bp.route("/", methods=["GET"])
def get_products():
    products = Product.query.all()

    return jsonify({
        "success": True,
        "products": products_schema.dump(products)
    }), 200


@product_bp.route("/<int:product_id>", methods=["GET"])
def get_one_product(product_id):
    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({
            "success": False,
            "error": "Product not found"
        }), 404

    return jsonify({
        "success": True,
        "product": product_schema.dump(product)
    }), 200


@product_bp.route("/", methods=["POST"])
def create_product():
    try:
        data = request.get_json()
        validated_data = product_schema.load(data)

        product = Product(
            product_name=validated_data["product_name"],
            brand_id=validated_data["brand_id"],
            category_id=validated_data["category_id"],
            cocoa_percent=validated_data.get("cocoa_percent"),
            weight_g=validated_data.get("weight_g"),
        )

        db.session.add(product)
        db.session.commit()

        return jsonify({
            "success": True,
            "product": product_schema.dump(product)
        }), 201

    except ValidationError as err:
        return jsonify({
            "success": False,
            "errors": err.messages
        }), 400

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@product_bp.route("/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({
            "success": False,
            "error": "Product not found"
        }), 404

    try:
        data = request.get_json()
        validated_data = product_schema.load(data, partial=True)

        product.product_name = validated_data.get("product_name", product.product_name)
        product.brand_id = validated_data.get("brand_id", product.brand_id)
        product.category_id = validated_data.get("category_id", product.category_id)
        product.cocoa_percent = validated_data.get("cocoa_percent", product.cocoa_percent)
        product.weight_g = validated_data.get("weight_g", product.weight_g)

        db.session.commit()

        return jsonify({
            "success": True,
            "product": product_schema.dump(product)
        }), 200

    except ValidationError as err:
        return jsonify({
            "success": False,
            "errors": err.messages
        }), 400

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@product_bp.route("/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({
            "success": False,
            "error": "Product not found"
        }), 404

    db.session.delete(product)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Product deleted"
    }), 200
