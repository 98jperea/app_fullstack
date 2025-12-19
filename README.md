<!--README.md es para explicar y documentar el proyecto de forma clara y accesible-->
# Sistema de Gestión de Productos y Proveedores

Este proyecto es una aplicación web desarrollada con **Python**, **Flask** y **SQLite**, diseñada para gestionar productos, proveedores y usuarios dentro de una empresa de suministros. Incluye autenticación, roles y un panel administrativo.

---

## Características principales

- Sistema de login con contraseñas encriptadas.
- Usuario administrador con acceso completo.
- Gestión completa de **productos**:
  - Crear
  - Editar
  - Eliminar
  - Listar
- Gestión de **proveedores**:
  - Crear
  - Editar
  - Eliminar
  - Listar
- Control de acceso mediante roles (admin / cliente).
- Base de datos SQLite.
- Plantillas HTML usando Bootstrap.

---

## Estructura del proyecto

proyecto/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│ └── models.py
│
├── templates/
│ ├── base.html
│ ├── login.html
│ ├── dashboard.html
│ ├── productos.html
│ ├── crear_producto.html
│ ├── editar_producto.html
│ ├── proveedores.html
│ ├── crear_proveedor.html
│ └── editar_proveedor.html
│
└── static/
└── styles.css

---

## 🛠️ Instalación y ejecución

### 1️⃣ Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd proyecto

python -m venv venv
source venv/bin/activate    # Linux / Mac
venv\Scripts\activate       # Windows

pip install -r requirements.txt

python app.py

http://localhost:5000

Email: admin@admin.com
Contraseña: admin123
Rol: admin