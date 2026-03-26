# Módulo 7 – Ecommerce con Django

Proyecto de administración de productos para un e-commerce, desarrollado con Django y Bootstrap 5.

---

## Link Github 
https://github.com/NicoAravena95/Modulo7_Ecommerce.git

## Motor de base de datos utilizado

**SQLite3** — base de datos incluida por defecto en Django, no requiere instalación adicional.

---

## Descripción del modelo de datos

### Category (Categoría)
| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | AutoField | Clave primaria (auto) |
| name | CharField | Nombre de la categoría |

### Product (Producto)
| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | AutoField | Clave primaria (auto) |
| name | CharField | Nombre del producto |
| description | TextField | Descripción del producto |
| price | DecimalField | Precio (mayor a 0) |
| stock | PositiveIntegerField | Cantidad en stock |
| category | ForeignKey → Category | Relación con categoría (puede ser nula) |
| created_at | DateTimeField | Fecha de creación (automática) |
| updated_at | DateTimeField | Fecha de última modificación (automática) |

**Relación:** Un producto pertenece a una categoría (ForeignKey). Una categoría puede tener muchos productos.

---

## Rutas principales del módulo

| URL | Vista | Descripción |
|-----|-------|-------------|
| `/products/` | product_list | Listado de todos los productos |
| `/products/create/` | product_create | Formulario para crear un producto |
| `/products/edit/<id>/` | product_edit | Formulario para editar un producto |
| `/products/delete/<id>/` | product_delete | Confirmar y eliminar un producto |
| `/admin/` | Django Admin | Panel de administración de Django |

---

## Pasos para ejecutar el proyecto

### 1. Instalar Django

```bash
pip install django
```

### 2. Ir a la carpeta del proyecto

```bash
cd ecommerce
```

### 3. Aplicar las migraciones

```bash
python manage.py migrate
```

### 4. Crear un superusuario (para acceder al panel admin)

```bash
python manage.py createsuperuser
```

Ingresar nombre de usuario, email y contraseña cuando se soliciten.

### 5. Iniciar el servidor

```bash
python manage.py runserver
```

### 6. Abrir en el navegador

- Módulo de productos: http://127.0.0.1:8000/products/
- Panel de administración: http://127.0.0.1:8000/admin/

---

## Funcionalidades implementadas

- Listar todos los productos almacenados en la base de datos
- Crear nuevos productos mediante formulario con validaciones
- Editar productos existentes
- Eliminar productos con confirmación
- Mensajes de éxito y error al realizar operaciones
- Registro de modelos en el panel administrativo de Django
- Relación Producto → Categoría mediante ForeignKey

---

## Evidencias

### 1. Listado de productos – primer producto creado
![Listado con mensaje de éxito al crear producto](evidencias/evidencia%201.jpg)

---

### 2. Formulario de creación de producto
![Formulario crear producto con datos ingresados](evidencias/evidencia%202.jpg)

---

### 3. Listado de productos con dos productos registrados
![Listado con Platano y Lechuga](evidencias/evidencia%203.jpg)

---

### 4. Panel de administración de Django – vista principal
![Django Admin mostrando modelos Categorías y Productos](evidencias/evidencia%204.jpg)

---

### 5. Django Admin – listado de productos
![Admin mostrando los 2 productos registrados](evidencias/evidencia%205.jpg)

---

### 6. Django Admin – listado de categorías
![Admin mostrando categorías Verduras y Frutas creadas](evidencias/evidencia%206.jpg)

---

### 7. Formulario de edición con selector de categoría
![Formulario editar producto con dropdown de categorías abierto](evidencias/evidencia%207.jpg)

---

### 8. Listado tras editar producto – categoría asignada
![Listado mostrando Platano con categoría Frutas asignada](evidencias/evidencia%208.jpg)

---

## Estructura del proyecto

```
ecommerce/
├── manage.py
├── README.md
├── db.sqlite3              (se genera al migrar)
├── ecommerce/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── products/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    └── templates/
        └── products/
            ├── base.html
            ├── product_list.html
            ├── product_form.html
            └── product_confirm_delete.html
```
