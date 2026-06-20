from .extensions import db


class Brand(db.Model):
    __tablename__ = "brand"

    brand_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    products = db.relationship("Product", back_populates="brand", cascade="all, delete")

    def __repr__(self):
        return f"[id: {self.brand_id}, brand: {self.name}]"


class Category(db.Model):
    __tablename__ = "category"

    category_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    products = db.relationship("Product", back_populates="category", cascade="all, delete")

    def __repr__(self):
        return f"[id: {self.category_id}, category: {self.name}]"


class Product(db.Model):
    __tablename__ = "product"

    product_id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(200), nullable=False)
    brand_id = db.Column(db.Integer, db.ForeignKey("brand.brand_id", ondelete="CASCADE"), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey("category.category_id", ondelete="CASCADE"), nullable=False)
    cocoa_percent = db.Column(db.Integer)
    weight_g = db.Column(db.Integer)

    brand = db.relationship("Brand", back_populates="products")
    category = db.relationship("Category", back_populates="products")
    sales = db.relationship("Sale", back_populates="product", cascade="all, delete")

    def __repr__(self):
        return f"[id: {self.product_id}, product: {self.product_name}]"


class StoreType(db.Model):
    __tablename__ = "store_type"

    type_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    stores = db.relationship("Store", back_populates="store_type", cascade="all, delete")

    def __repr__(self):
        return f"[id: {self.type_id}, store_type: {self.name}]"


class Store(db.Model):
    __tablename__ = "store"

    store_id = db.Column(db.Integer, primary_key=True)
    store_name = db.Column(db.String(200), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    type_id = db.Column(db.Integer, db.ForeignKey("store_type.type_id", ondelete="CASCADE"), nullable=False)

    store_type = db.relationship("StoreType", back_populates="stores")
    sales = db.relationship("Sale", back_populates="store", cascade="all, delete")

    def __repr__(self):
        return f"[id: {self.store_id}, store: {self.store_name}]"


class Customer(db.Model):
    __tablename__ = "customer"

    customer_id = db.Column(db.Integer, primary_key=True)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(20))
    loyalty_member = db.Column(db.Boolean, nullable=False, default=False)
    join_date = db.Column(db.Date)

    sales = db.relationship("Sale", back_populates="customer", cascade="all, delete")

    def __repr__(self):
        return f"[id: {self.customer_id}, customer_age: {self.age}]"


class Sale(db.Model):
    __tablename__ = "sale"

    order_id = db.Column(db.Integer, primary_key=True)
    order_date = db.Column(db.Date, nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("product.product_id", ondelete="CASCADE"), nullable=False)
    store_id = db.Column(db.Integer, db.ForeignKey("store.store_id", ondelete="CASCADE"), nullable=False)
    customer_id = db.Column(db.Integer, db.ForeignKey("customer.customer_id", ondelete="CASCADE"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    discount = db.Column(db.Float, nullable=False)
    revenue = db.Column(db.Float, nullable=False)
    cost = db.Column(db.Float, nullable=False)
    profit = db.Column(db.Float, nullable=False)

    product = db.relationship("Product", back_populates="sales")
    store = db.relationship("Store", back_populates="sales")
    customer = db.relationship("Customer", back_populates="sales")

    def __repr__(self):
        return f"[id: {self.order_id}, revenue: {self.revenue}]"
