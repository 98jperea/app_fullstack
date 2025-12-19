import os
from flask import Flask, render_template, redirect, request, url_for, abort
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from functools import wraps
from models.models import db, User, Producto, Proveedor, Venta, Compra

# --------------------------------------------------
# CONFIGURACIÓN APP
# --------------------------------------------------
app = Flask(__name__)
app.config["SECRET_KEY"] = "clave-super-secreta"

# Crear ruta absoluta a la base de datos
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "database")

# Crear carpeta database si no existe
os.makedirs(DB_PATH, exist_ok=True)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(DB_PATH, "empresa.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# --------------------------------------------------
# LOGIN MANAGER
# --------------------------------------------------
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# Cargar usuario
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Decorador de administrador
def admin_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or current_user.rol != "admin":
            return abort(403)
        return func(*args, **kwargs)
    return wrapper

# --------------------------------------------------
# RUTAS
# --------------------------------------------------

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="Credenciales incorrectas")

    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

# --------------------------------------------------
# PRODUCTOS
# --------------------------------------------------

@app.route("/productos")
@login_required
def productos():
    lista_productos = Producto.query.all()
    return render_template("productos.html", productos=lista_productos)

@app.route("/crear_producto", methods=["GET", "POST"])
@login_required
@admin_required
def crear_producto():
    if request.method == "GET":
        proveedores = Proveedor.query.all()
        return render_template("crear_producto.html", proveedores=proveedores)

    nuevo = Producto(
        nombre=request.form["nombre"],
        descripcion=request.form["descripcion"],
        precio=request.form["precio"],
        stock=request.form["stock"],
        ubicacion=request.form["ubicacion"],
        proveedor_id=request.form["proveedor_id"] or None
    )

    db.session.add(nuevo)
    db.session.commit()
    return redirect(url_for("productos"))

@app.route("/editar_producto/<int:id>", methods=["GET", "POST"])
@login_required
@admin_required
def editar_producto(id):
    producto = Producto.query.get_or_404(id)

    if request.method == "GET":
        proveedores = Proveedor.query.all()
        return render_template("editar_producto.html", producto=producto, proveedores=proveedores)

    producto.nombre = request.form["nombre"]
    producto.descripcion = request.form["descripcion"]
    producto.precio = request.form["precio"]
    producto.stock = request.form["stock"]
    producto.ubicacion = request.form["ubicacion"]
    producto.proveedor_id = request.form["proveedor_id"] or None

    db.session.commit()
    return redirect(url_for("productos"))

@app.route("/eliminar_producto/<int:id>")
@login_required
@admin_required
def eliminar_producto(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for("productos"))

# --------------------------------------------------
# PROVEEDORES
# --------------------------------------------------

@app.route("/proveedores")
@login_required
def proveedores():
    lista = Proveedor.query.all()
    return render_template("proveedores.html", proveedores=lista)

@app.route("/crear_proveedor", methods=["GET", "POST"])
@login_required
@admin_required
def crear_proveedor():
    if request.method == "GET":
        return render_template("crear_proveedor.html")

    nuevo = Proveedor(
        nombre_empresa=request.form["nombre_empresa"],
        telefono=request.form["telefono"],
        email=request.form["email"],
        direccion=request.form["direccion"],
        cif=request.form["cif"]
    )

    db.session.add(nuevo)
    db.session.commit()
    return redirect(url_for("proveedores"))

@app.route("/editar_proveedor/<int:id>", methods=["GET", "POST"])
@login_required
@admin_required
def editar_proveedor(id):
    proveedor = Proveedor.query.get_or_404(id)

    if request.method == "GET":
        return render_template("editar_proveedor.html", proveedor=proveedor)

    proveedor.nombre_empresa = request.form["nombre_empresa"]
    proveedor.telefono = request.form["telefono"]
    proveedor.email = request.form["email"]
    proveedor.direccion = request.form["direccion"]
    proveedor.cif = request.form["cif"]

    db.session.commit()
    return redirect(url_for("proveedores"))

@app.route("/eliminar_proveedor/<int:id>")
@login_required
@admin_required
def eliminar_proveedor(id):
    proveedor = Proveedor.query.get_or_404(id)
    db.session.delete(proveedor)
    db.session.commit()
    return redirect(url_for("proveedores"))

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")

# Ruta de Estadísticas
@app.route("/estadisticas")
@login_required
def estadisticas():

    total_productos = Producto.query.count()
    total_proveedores = Proveedor.query.count()

    # Totales de movimientos
    total_ventas = Venta.query.count()
    total_compras = Compra.query.count()

    # Suma de unidades vendidas y compradas
    unidades_vendidas = db.session.query(db.func.sum(Venta.cantidad)).scalar() or 0
    unidades_compradas = db.session.query(db.func.sum(Compra.cantidad)).scalar() or 0

    return render_template(
        "estadisticas.html",
        total_productos=total_productos,
        total_proveedores=total_proveedores,
        total_ventas=total_ventas,
        total_compras=total_compras,
        unidades_vendidas=unidades_vendidas,
        unidades_compradas=unidades_compradas
    )


# --------------------------------------------------
# INICIO DE LA APLICACIÓN
# --------------------------------------------------

if __name__ == "__main__":
    with app.app_context():

        # Crear tablas siempre antes de consultas
        db.create_all()

        # Crear usuario admin si no existe
        if not User.query.filter_by(email="admin@admin.com").first():
            admin = User(
                nombre="Administrador",
                email="admin@admin.com",
                rol="admin"
            )
            admin.set_password("admin123")
            db.session.add(admin)
            db.session.commit()

        usuario = User.query.filter_by(email="usuario@correo.com").first()
        if not usuario:
            usuario = User(
                nombre="Usuario Normal",
                email="usuario@correo.com",
                rol="cliente"   # o "user" si lo prefieres
            )
            usuario.set_password("usuario123")
            db.session.add(usuario)
            db.session.commit()

    app.run(debug=True)
