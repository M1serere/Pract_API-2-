from marshmallow import fields
from app.extensions import ma


class ProductFullInfoSchema(ma.Schema):
    product_id = fields.Int()
    product_name = fields.Str()
    brand = fields.Str()
    category = fields.Str()
    cocoa_percent = fields.Int()
    weight_g = fields.Int()


class ProductStatSchema(ma.Schema):
    id = fields.Int()
    name = fields.Str()
    min_value = fields.Float()
    max_value = fields.Float()
    avg_value = fields.Float()


products_full_info_schema = ProductFullInfoSchema(many=True)
product_stats_schema = ProductStatSchema(many=True)