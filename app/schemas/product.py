from app.extensions import ma
from app.models import Product, Brand, Category


class BrandSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Brand


class CategorySchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Category


class ProductSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product

    brand_id = ma.auto_field()
    category_id = ma.auto_field()

    brand = ma.Nested(BrandSchema)
    category = ma.Nested(CategorySchema)


product_schema = ProductSchema()
products_schema = ProductSchema(many=True)