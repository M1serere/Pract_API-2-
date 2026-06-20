from flask import Blueprint, render_template
from sqlalchemy import func

from .extensions import db
from .models import Brand, Category, Product, Sale, Store, StoreType

main = Blueprint("main", __name__)


@main.route("/")
def index():
    def unpack_query(result):
        return result.statement.columns.keys(), result.all()

    brands_result = db.session.query(
        Brand.brand_id,
        Brand.name.label("Бренд"),
    ).select_from(Brand)

    categories_result = db.session.query(
        Category.category_id,
        Category.name.label("Категория"),
    ).select_from(Category)

    products_result = (
        db.session.query(
            Product.product_id,
            Product.product_name.label("Товар"),
            Brand.name.label("Бренд"),
            Category.name.label("Категория"),
            Product.cocoa_percent.label("Какао, %"),
            Product.weight_g.label("Вес, г"),
        )
        .join(Product.brand)
        .join(Product.category)
    )

    related_filtered_result = (
        db.session.query(
            Sale.order_id.label("Заказ"),
            Product.product_name.label("Товар"),
            Brand.name.label("Бренд"),
            Category.name.label("Категория"),
            Sale.quantity.label("Количество"),
            Sale.revenue.label("Выручка"),
        )
        .join(Sale.product)
        .join(Product.brand)
        .join(Product.category)
        .filter(Category.name == "Dark", Sale.quantity >= 4)
        .order_by(Sale.revenue.desc(), Product.product_name)
        .limit(15)
    )

    related_calculated_result = (
        db.session.query(
            Sale.order_id.label("Заказ"),
            Product.product_name.label("Товар"),
            Store.store_name.label("Магазин"),
            Sale.quantity.label("Количество"),
            Sale.unit_price.label("Цена за ед."),
            func.round(Sale.quantity * Sale.unit_price, 2).label("Сумма без скидки"),
            func.round(Sale.quantity * Sale.unit_price * Sale.discount, 2).label("Сумма скидки"),
            Sale.revenue.label("Выручка"),
        )
        .join(Sale.product)
        .join(Sale.store)
        .order_by(Sale.revenue.desc(), Sale.order_id)
        .limit(15)
    )

    grouped_aggregate_result = (
        db.session.query(
            StoreType.name.label("Тип магазина"),
            func.count(Sale.order_id).label("Количество продаж"),
            func.round(func.avg(Sale.profit), 2).label("Средняя прибыль"),
            func.round(func.sum(Sale.profit), 2).label("Общая прибыль"),
            func.round(func.max(Sale.revenue), 2).label("Макс. выручка"),
        )
        .join(StoreType.stores)
        .join(Store.sales)
        .group_by(StoreType.type_id, StoreType.name)
        .order_by(func.sum(Sale.profit).desc())
    )

    grouped_filtered_result = (
        db.session.query(
            Store.country.label("Страна"),
            func.count(Sale.order_id).label("Количество продаж"),
            func.round(func.avg(Sale.revenue), 2).label("Средняя выручка"),
            func.round(func.sum(Sale.profit), 2).label("Общая прибыль"),
        )
        .join(Store.sales)
        .filter(Sale.revenue >= 30)
        .group_by(Store.country)
        .having(func.avg(Sale.revenue) >= 31)
        .having(func.sum(Sale.profit) >= 50000)
        .order_by(func.sum(Sale.profit).desc())
    )

    product_profit_cte = (
        db.session.query(
            Sale.product_id.label("product_id"),
            func.count(Sale.order_id).label("orders_count"),
            func.round(func.sum(Sale.profit), 2).label("total_profit"),
        )
        .group_by(Sale.product_id)
        .cte("product_profit")
    )

    average_profit_subquery = db.session.query(
        func.avg(product_profit_cte.c.total_profit)
    ).scalar_subquery()

    cte_result = (
        db.session.query(
            Product.product_name.label("Товар"),
            Brand.name.label("Бренд"),
            product_profit_cte.c.orders_count.label("Количество заказов"),
            product_profit_cte.c.total_profit.label("Общая прибыль"),
        )
        .join(product_profit_cte, product_profit_cte.c.product_id == Product.product_id)
        .join(Product.brand)
        .filter(product_profit_cte.c.total_profit > average_profit_subquery)
        .order_by(product_profit_cte.c.total_profit.desc(), Product.product_name)
        .limit(15)
    )

    (
        brands_head,
        brands_body,
    ) = unpack_query(brands_result)
    (
        categories_head,
        categories_body,
    ) = unpack_query(categories_result)
    (
        products_head,
        products_body,
    ) = unpack_query(products_result)
    (
        related_filtered_head,
        related_filtered_body,
    ) = unpack_query(related_filtered_result)
    (
        related_calculated_head,
        related_calculated_body,
    ) = unpack_query(related_calculated_result)
    (
        grouped_aggregate_head,
        grouped_aggregate_body,
    ) = unpack_query(grouped_aggregate_result)
    (
        grouped_filtered_head,
        grouped_filtered_body,
    ) = unpack_query(grouped_filtered_result)
    (
        cte_head,
        cte_body,
    ) = unpack_query(cte_result)

    return render_template(
        "index.html",
        brands_head=brands_head,
        brands_body=brands_body,
        categories_head=categories_head,
        categories_body=categories_body,
        products_head=products_head,
        products_body=products_body,
        related_filtered_head=related_filtered_head,
        related_filtered_body=related_filtered_body,
        related_calculated_head=related_calculated_head,
        related_calculated_body=related_calculated_body,
        grouped_aggregate_head=grouped_aggregate_head,
        grouped_aggregate_body=grouped_aggregate_body,
        grouped_filtered_head=grouped_filtered_head,
        grouped_filtered_body=grouped_filtered_body,
        cte_head=cte_head,
        cte_body=cte_body,
    )
