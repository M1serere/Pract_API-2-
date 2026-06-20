from flask import Flask

from .config import DevelopmentConfig
from .extensions import db, ma
from .models import Brand, Category, Customer, Product, Sale, Store, StoreType
from .upload_db import (
    brand_upload,
    category_upload,
    customer_upload,
    product_upload,
    sale_upload,
    store_type_upload,
    store_upload,
)
from app.views import main
from app.routes.product import product_bp
from app.routes.aggregate import aggregate_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)
    app.json.ensure_ascii = False

    db.init_app(app)
    ma.init_app(app)

    with app.app_context():
        db.create_all()
        brand_upload()
        category_upload()
        store_type_upload()
        product_upload()
        store_upload()
        customer_upload()
        sale_upload()

    app.register_blueprint(main)
    app.register_blueprint(product_bp, url_prefix="/api/v1/products")
    app.register_blueprint(aggregate_bp, url_prefix="/api/v1/aggregate")

    return app