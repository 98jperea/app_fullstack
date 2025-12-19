from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

# -----------------------------------------------------
# MODELO DE USUARIOS
# -----------------------------------------------------
class User(UserMixin, db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    rol = db.Column(db.String(20), nullable=False)  # admin / cliente

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)


# -----------------------------------------------------
# MODELO DE PROVEEDORES
# -----------------------------------------------------
class Proveedor(db.Model):
    __tablename__ = "proveedores"

    id = db.Column(db.Integer, primary_key=True)
    nombre_empresa = db.Column(db.String(120), nullable=False)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(120))
    direccion = db.Column(db.String(200))
    cif = db.Column(db.String(20))

    productos = db.relationship("Producto", backref="proveedor", lazy=True)


# -----------------------------------------------------
# MODELO DE PRODUCTOS
# -----------------------------------------------------
class Producto(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    descripcion = db.Column(db.Text)
    precio = db.Column(db.Float)
    stock = db.Column(db.Integer, default=0)
    ubicacion = db.Column(db.String(120))

    # Nuevos campos
    color = db.Column(db.String(50))
    categoria = db.Column(db.String(50))
    precio_compra = db.Column(db.Float)
    precio_venta = db.Column(db.Float)
    stock_minimo = db.Column(db.Integer, default=10)
    stock_maximo = db.Column(db.Integer, default=100)

    proveedor_id = db.Column(db.Integer, db.ForeignKey("proveedores.id"))

    ventas = db.relationship("Venta", backref="producto", lazy=True)
    compras = db.relationship("Compra", backref="producto", lazy=True)


# -----------------------------------------------------
# MODELOS DE MOVIMIENTOS (VENTAS / COMPRAS)
# -----------------------------------------------------
class Venta(db.Model):
    __tablename__ = "ventas"

    id = db.Column(db.Integer, primary_key=True)
    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"))
    cantidad = db.Column(db.Integer, nullable=False)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)


class Compra(db.Model):
    __tablename__ = "compras"

    id = db.Column(db.Integer, primary_key=True)
    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"))
    cantidad = db.Column(db.Integer, nullable=False)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)