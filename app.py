from flask import Flask, request, jsonify, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from flask import flash
import os

# ------------------- CONFIGURACIÓN -------------------
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "Perrillo1981")
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://user1:User1234@localhost/gestion_ventas"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# ------------------- MODELOS -------------------

class Proveedor(db.Model):
    __tablename__ = "proveedores"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    calle = db.Column(db.String(120), nullable=False)
    numero = db.Column(db.String(20), nullable=False)
    comunidad = db.Column(db.String(120), nullable=False)
    ciudad = db.Column(db.String(120), nullable=False)
    telefono = db.Column(db.String(30), nullable=False)
    pagina_web = db.Column(db.String(255))

class Cliente(db.Model):
    __tablename__ = "clientes"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    calle = db.Column(db.String(120), nullable=False)
    numero = db.Column(db.String(20), nullable=False)
    comunidad = db.Column(db.String(120), nullable=False)
    ciudad = db.Column(db.String(120), nullable=False)
    telefonos = db.relationship("ClienteTelefono", backref="cliente", lazy="joined")
    
class ClienteTelefono(db.Model):
    __tablename__ = "clientes_telefonos"
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id"), nullable=False)
    telefono = db.Column(db.String(30), nullable=False)


class Categoria(db.Model):
    __tablename__ = "categorias"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), unique=True, nullable=False)
    productos = db.relationship("Producto", backref="categoria", lazy=True)

class Producto(db.Model):
    __tablename__ = "productos"
    id = db.Column(db.Integer, primary_key=True)
    sku = db.Column(db.String(50), unique=True, nullable=False)
    nombre = db.Column(db.String(150), nullable=False)
    precio = db.Column(db.Numeric(12,2), nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"))

class Venta(db.Model):
    __tablename__ = "ventas"
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id"), nullable=False)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    total = db.Column(db.Numeric(12,2), default=0)
    cliente = db.relationship("Cliente", backref="ventas")
    partidas = db.relationship("VentaPartida", backref="venta", cascade="all, delete-orphan")

class VentaPartida(db.Model):
    __tablename__ = "ventas_partidas"
    id = db.Column(db.Integer, primary_key=True)
    venta_id = db.Column(db.Integer, db.ForeignKey("ventas.id"), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Numeric(12,2), nullable=False)
    subtotal = db.Column(db.Numeric(12,2), nullable=False)
    producto = db.relationship("Producto")

# ------------------- API REST -------------------

@app.get("/api/proveedores")
def api_proveedores():
    return jsonify([{
        "id": p.id, "nombre": p.nombre, "telefono": p.telefono,
        "direccion": f"{p.calle} {p.numero}, {p.comunidad}, {p.ciudad}",
        "pagina_web": p.pagina_web
    } for p in Proveedor.query.all()])

@app.get("/api/clientes")
def api_clientes():
    return jsonify([{
        "id": c.id, "nombre": c.nombre,
        "direccion": f"{c.calle} {c.numero}, {c.comunidad}, {c.ciudad}",
        "telefonos": [t.telefono for t in c.telefonos]
    } for c in Cliente.query.all()])

@app.get("/api/productos")
def api_productos():
    return jsonify([{
        "id": p.id, "sku": p.sku, "nombre": p.nombre,
        "precio": float(p.precio), "stock": p.stock
    } for p in Producto.query.all()])

@app.get("/api/ventas")
def api_ventas():
    return jsonify([{
        "id": v.id, "cliente": v.cliente.nombre,
        "fecha": v.fecha.strftime("%Y-%m-%d %H:%M"),
        "total": float(v.total),
        "partidas": [{
            "producto": item.producto.nombre,
            "cantidad": item.cantidad,
            "precio_unitario": float(item.precio_unitario),
            "subtotal": float(item.subtotal)
        } for item in v.partidas]
    } for v in Venta.query.all()])

# ------------------- VISTAS HTML -------------------

@app.get("/")
def home():
    return redirect(url_for("dashboard"))

@app.get("/dashboard")
def dashboard():
    return render_template("index.html",
                           total_proveedores=Proveedor.query.count(),
                           total_clientes=Cliente.query.count(),
                           total_productos=Producto.query.count(),
                           total_ventas=Venta.query.count())

# ------- PROVEEDORES -------

@app.get("/proveedores")
def vista_proveedores():
    return render_template("proveedores/list.html", proveedores=Proveedor.query.all())

@app.get("/proveedores/nuevo")
def form_proveedor():
    return render_template("proveedores/form.html", proveedor=None)

@app.post("/proveedores/nuevo")
def crear_proveedor_html():
    data = request.form
    p = Proveedor(
        nombre=data["nombre"], calle=data["calle"], numero=data["numero"],
        comunidad=data["comunidad"], ciudad=data["ciudad"], telefono=data["telefono"],
        pagina_web=data.get("pagina_web")
    )
    db.session.add(p)
    db.session.commit()
    return redirect(url_for("vista_proveedores"))

@app.get("/proveedores/<int:pid>/editar")
def editar_proveedor_form(pid):
    return render_template("proveedores/form.html", proveedor=Proveedor.query.get_or_404(pid))

@app.post("/proveedores/<int:pid>/editar")
def editar_proveedor(pid):
    p = Proveedor.query.get_or_404(pid)
    data = request.form
    p.nombre, p.calle, p.numero = data["nombre"], data["calle"], data["numero"]
    p.comunidad, p.ciudad, p.telefono = data["comunidad"], data["ciudad"], data["telefono"]
    p.pagina_web = data.get("pagina_web")
    db.session.commit()
    return redirect(url_for("vista_proveedores"))

@app.get("/proveedores/<int:pid>/eliminar")
def eliminar_proveedor_html(pid):
    db.session.delete(Proveedor.query.get_or_404(pid))
    db.session.commit()
    return redirect(url_for("vista_proveedores"))

# ------- CLIENTES -------

@app.get("/clientes")
def vista_clientes():
    return render_template("clientes/list.html", clientes=Cliente.query.all())

@app.get("/clientes/nuevo")
def form_cliente():
    return render_template("clientes/form.html", cliente=None)

@app.post("/clientes/nuevo")
def crear_cliente_html():
    data = request.form
    c = Cliente(nombre=data["nombre"], calle=data["calle"],
                numero=data["numero"], comunidad=data["comunidad"],
                ciudad=data["ciudad"])
    db.session.add(c)
    db.session.flush()
    for t in data.get("telefonos", "").split(","):
        if t.strip():
            db.session.add(ClienteTelefono(cliente_id=c.id, telefono=t.strip()))
    db.session.commit()
    return redirect(url_for("vista_clientes"))

@app.get("/clientes/<int:pid>/editar")
def editar_cliente_form(pid):
    return render_template("clientes/form.html", cliente=Cliente.query.get_or_404(pid))


@app.post("/clientes/<int:pid>/editar")
def editar_cliente(pid):
    c = Cliente.query.get_or_404(pid)
    data = request.form

    # Actualizar campos del cliente
    c.nombre = data["nombre"]
    c.calle = data["calle"]
    c.numero = data["numero"]
    c.comunidad = data["comunidad"]
    c.ciudad = data["ciudad"]
    db.session.add(c)
    db.session.flush()

    # Eliminar teléfonos anteriores
    ClienteTelefono.query.filter_by(cliente_id=c.id).delete()

    # Agregar nuevos teléfonos únicos
    telefonos = set(t.strip() for t in data.get("telefonos", "").split(",") if t.strip())
    for t in telefonos:
        db.session.add(ClienteTelefono(cliente_id=c.id, telefono=t))

    db.session.commit()
    return redirect(url_for("vista_clientes"))



@app.get("/clientes/<int:pid>/eliminar")
def eliminar_cliente_html(pid):
    db.session.delete(Cliente.query.get_or_404(pid))
    db.session.commit()
    return redirect(url_for("vista_clientes"))


# ------- PRODUCTOS -------

@app.get("/productos")
def vista_productos():
    productos = Producto.query.options(db.joinedload(Producto.categoria)).all()
    return render_template("productos/list.html", productos=productos)

@app.get("/productos/nuevo")
def form_producto():
    return render_template("productos/form.html", producto=None, categorias=Categoria.query.all())

@app.get("/productos/<int:pid>/editar")
def editar_producto_form(pid):
    producto = Producto.query.get_or_404(pid)
    return render_template("productos/form.html", producto=producto, categorias=Categoria.query.all())

@app.post("/productos/nuevo")
def crear_producto_html():
    data = request.form
    p = Producto(
        sku=data["sku"],
        nombre=data["nombre"],
        precio=data["precio"],
        stock=data["stock"],
        categoria_id=data.get("categoria_id") or None
    )
    db.session.add(p)
    db.session.commit()
    return redirect(url_for("vista_productos"))

@app.post("/productos/<int:pid>/editar")
def actualizar_producto(pid):
    producto = Producto.query.get_or_404(pid)
    data = request.form

    producto.sku = data["sku"]
    producto.nombre = data["nombre"]
    producto.precio = data["precio"]
    producto.stock = data["stock"]
    producto.categoria_id = data.get("categoria_id") or None

    db.session.commit()
    return redirect(url_for("vista_productos"))


#-------- CATEGORIAS--------

@app.get("/categorias")
def vista_categorias():
    categorias = Categoria.query.order_by(Categoria.nombre).all()
    return render_template("categorias/list.html", categorias=categorias)

@app.get("/categorias/nueva")
def form_categoria():
    return render_template("categorias/form.html", categoria=None)

@app.post("/categorias/nueva")
def crear_categoria():
    data = request.form
    c = Categoria(nombre=data["nombre"])
    db.session.add(c)
    db.session.commit()
    return redirect(url_for("vista_categorias"))

@app.get("/categorias/<int:cid>/editar")
def editar_categoria_form(cid):
    categoria = Categoria.query.get_or_404(cid)
    return render_template("categorias/form.html", categoria=categoria)

@app.post("/categorias/<int:cid>/editar")
def actualizar_categoria(cid):
    categoria = Categoria.query.get_or_404(cid)
    data = request.form
    categoria.nombre = data["nombre"]
    db.session.commit()
    return redirect(url_for("vista_categorias"))

@app.get("/categorias/<int:cid>/eliminar")
def eliminar_categoria(cid):
    categoria = Categoria.query.get_or_404(cid)
    db.session.delete(categoria)
    db.session.commit()
    return redirect(url_for("vista_categorias"))


# ------- VENTAS -------

@app.get("/ventas")
def vista_ventas():
    return render_template("ventas/list.html", ventas=Venta.query.order_by(Venta.fecha.desc()).all())

@app.get("/ventas/nueva")
def form_venta():
    return render_template("ventas/form.html",
                           clientes=Cliente.query.all(),
                           productos=Producto.query.all())

@app.post("/ventas/nueva")
def crear_venta_html():
    data = request.form
    venta = Venta(cliente_id=data["cliente_id"])
    db.session.add(venta)
    db.session.flush()

    total = 0
    for producto in Producto.query.all():
        raw = data.get(f"cant_{producto.id}", "").strip()
        if raw.isdigit():
            cant = int(raw)
            if cant > 0:
                subtotal = cant * float(producto.precio)
                producto.stock -= cant
                vp = VentaPartida(
                    venta_id=venta.id,
                    producto_id=producto.id,
                    cantidad=cant,
                    precio_unitario=producto.precio,
                    subtotal=subtotal
                )
                total += subtotal
                db.session.add(vp)

    # 🚫 Si no hay productos válidos, no guardar la venta
    if total == 0:
        flash("Debes seleccionar al menos un producto con cantidad mayor a cero.", "warning")
        db.session.rollback()
        return redirect(url_for("form_venta"))  # o mostrar un mensaje si prefieres

    venta.total = total
    db.session.commit()
    return redirect(url_for("vista_ventas"))


@app.get("/ventas/<int:vid>")
def detalle_venta(vid):
    return render_template("ventas/detalle.html", venta=Venta.query.get_or_404(vid))

@app.get("/ventas/<int:vid>/eliminar")
def eliminar_venta_html(vid):
    db.session.delete(Venta.query.get_or_404(vid))
    db.session.commit()
    return redirect(url_for("vista_ventas"))

# ------------------- INICIO -------------------

if __name__ == "__main__":
    app.run(debug=True)
