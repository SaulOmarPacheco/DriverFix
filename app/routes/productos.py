from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Producto

producto_bp = Blueprint('productos', __name__)

@producto_bp.route('/')
def listar_productos():

    productos = Producto.query.all()

    return render_template(
        'index.html',
        productos=productos
    )


@producto_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo_producto():

    if request.method == 'POST':

        nuevo = Producto(
            nombre=request.form['nombre'],
            marca=request.form['marca'],
            precio=request.form['precio'],
            stock=request.form['stock'],
            categoria=request.form['categoria'],
            descripcion=request.form['descripcion'],
            imagen=request.form['imagen']
        )

        db.session.add(nuevo)
        db.session.commit()

        return redirect(url_for('productos.listar_productos'))

    return render_template('form.html')


@producto_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar_producto(id):

    producto = Producto.query.get_or_404(id)

    if request.method == 'POST':

        producto.nombre = request.form['nombre']
        producto.marca = request.form['marca']
        producto.precio = request.form['precio']
        producto.stock = request.form['stock']
        producto.categoria = request.form['categoria']
        producto.descripcion = request.form['descripcion']
        producto.imagen = request.form['imagen']

        db.session.commit()

        return redirect(url_for('productos.listar_productos'))

    return render_template(
        'form.html',
        producto=producto
    )


@producto_bp.route('/eliminar/<int:id>')
def eliminar_producto(id):

    producto = Producto.query.get_or_404(id)

    db.session.delete(producto)
    db.session.commit()

    return redirect(url_for('productos.listar_productos'))