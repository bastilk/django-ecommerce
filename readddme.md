# Ecommerce Django - Módulo 7

## Descripción

Este proyecto implementa la capa de acceso a datos de un sistema de e-commerce utilizando Django y su ORM.  
Permite administrar el catálogo de productos mediante operaciones CRUD.

## Motor de base de datos

SQLite3

## Modelo de datos

El sistema utiliza dos modelos principales:

Categoria
- nombre

Producto
- nombre
- descripcion
- precio
- stock
- categoria (ForeignKey)

Cada producto pertenece a una categoría.

## Rutas principales

/products/
Listado de productos

/products/create/
Formulario para crear productos

/products/edit/<id>/
Editar producto existente

/products/delete/<id>/
Eliminar producto

## Tecnologías utilizadas

- Python
- Django
- SQLite
- HTML

## Ejecución del proyecto

1. Clonar o descargar el proyecto

2. Instalar Django

pip install django

3. Aplicar migraciones

python manage.py makemigrations  
python manage.py migrate

4. Crear superusuario

python manage.py createsuperuser

5. Ejecutar servidor

python manage.py runserver

6. Abrir navegador

http://127.0.0.1:8000/products/
