from flask import Flask, render_template, request
import pyodbc

app = Flask(__name__)

# ==========================================
# CONEXION SQL SERVER
# ==========================================

conexion = pyodbc.connect(

    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=ZJOSWHY\\SQLEXPRESS;'
    'DATABASE=MERMELAB;'
    'Trusted_Connection=yes;'
)

cursor = conexion.cursor()

# ==========================================
# RENDIMIENTOS
# ==========================================

rendimientos = {

    "manzana": 0.735,
    "fresa": 0.78,
    "piña": 0.55,
    "pera": 0.80,
    "mora": 0.76,
    "durazno": 0.74,
    "mango": 0.70,
    "guayaba": 0.68,
    "arándanos": 0.82,
    "frambuesa": 0.79,
    "kiwi": 0.72,
    "higo": 0.77,
    "maracuyá": 0.50,
    "melocotón": 0.74,
    "mango y maracuyá": 0.60,
    "frutos rojos": 0.80,
    "pera y manzana": 0.76
}

# ==========================================
# PAGINA PRINCIPAL
# ==========================================

@app.route("/")
def inicio():

    cursor.execute("""

        SELECT
            sabor,
            precio,
            stock_frascos

        FROM Mermelada

    """)

    mermeladas = cursor.fetchall()

    return render_template(

        "index.html",

        mermeladas=mermeladas
    )

# ==========================================
# RESIDUOS
# ==========================================

@app.route("/residuos", methods=["GET", "POST"])
def residuos():

    if request.method == "POST":

        fruta = request.form["fruta"]

        peso = float(
            request.form["peso"]
        )

        rendimiento = rendimientos[fruta]

        produccion = peso * rendimiento

        residuo = peso - produccion

        return render_template(

            "resultado.html",

            fruta=fruta,

            produccion=round(
                produccion, 2
            ),

            residuo=round(
                residuo, 2
            )
        )

    return render_template(

        "residuos.html",

        frutas=rendimientos.keys()
    )

# ==========================================
# RECETAS
# ==========================================

@app.route("/recetas")
def recetas():

    cursor.execute("""

        SELECT

            r.nombre AS receta,
            r.descripcion,
            r.cantidad_frascos,
            r.tamano_frasco_gramos,
            r.tiempo_preparacion_min,
            r.brix_min,
            r.brix_max,
            r.temperatura_min,
            r.temperatura_max,

            i.nombre AS ingrediente,

            ir.cantidad,

            ir.unidad_medida

        FROM Receta r

        JOIN Ingrediente_Receta ir
        ON r.id_receta = ir.id_receta

        JOIN Ingrediente i
        ON ir.id_ingrediente = i.id_ingrediente

        ORDER BY r.nombre

    """)

    recetas = cursor.fetchall()

    return render_template(

        "recetas.html",

        recetas=recetas
    )

# ==========================================
# INVENTARIO
# ==========================================

@app.route("/inventario")
def inventario():

    cursor.execute("""

        SELECT

            nombre,
            unidad_medida_base,
            stock_disponible

        FROM Ingrediente

    """)

    ingredientes = cursor.fetchall()

    return render_template(

        "inventario.html",

        ingredientes=ingredientes
    )

# ==========================================
# PRODUCCION
# ==========================================

@app.route("/produccion")
def produccion():

    cursor.execute("""

        SELECT

            p.id_produccion,
            r.nombre,
            p.cantidad_frascos,
            p.fecha_produccion

        FROM Produccion p

        JOIN Receta r
        ON p.id_receta = r.id_receta

    """)

    datos = cursor.fetchall()

    return render_template(

        "produccion.html",

        datos=datos
    )

# ==========================================
# VENTAS
# ==========================================

@app.route("/ventas")
def ventas():

    cursor.execute("""

        SELECT

            v.id_venta,
            c.nombre,
            v.fecha,
            v.total

        FROM Ventas v

        JOIN Cliente c
        ON v.id_cliente = c.id_cliente

    """)

    ventas = cursor.fetchall()

    return render_template(

        "ventas.html",

        ventas=ventas
    )

# ==========================================
# REGISTRO
# ==========================================

@app.route("/registro", methods=["GET", "POST"])
def registro():

    errores = []

    datos = None

    if request.method == "POST":

        datos = request.form

        nombre = request.form["nombre"]

        apellido = request.form["apellido"]

        email = request.form["email"]

        password = request.form["password"]

        confirmar = request.form["confirmar"]

        if nombre == "":

            errores.append(
                "El nombre es obligatorio"
            )

        if apellido == "":

            errores.append(
                "El apellido es obligatorio"
            )

        if email == "":

            errores.append(
                "El correo es obligatorio"
            )

        if len(password) < 8:

            errores.append(
                "La contraseña debe tener mínimo 8 caracteres"
            )

        if password != confirmar:

            errores.append(
                "Las contraseñas no coinciden"
            )

        if len(errores) == 0:

            return render_template(
                "registro_exito.html"
            )

    return render_template(

        "registro.html",

        errores=errores,

        datos=datos
    )

# ==========================================
# VER USUARIO
# ==========================================

@app.route("/usuario/<int:id>")
def ver_usuario(id):

    usuario = {

        "id": id,

        "nombre": "Víctor",

        "apellido": "Pérez",

        "correo": "victor@gmail.com"
    }

    return render_template(

        "ver_usuario.html",

        usuario=usuario
    )

# ==========================================
# LISTA DE USUARIOS
# ==========================================

@app.route("/usuarios")
def lista_usuarios():

    cursor.execute("""

        SELECT
            id_usuario AS id,
            nombre,
            apellido,
            correo

        FROM Usuario

    """)

    usuarios = cursor.fetchall()

    return render_template(

        "lista_usuarios.html",

        usuarios=usuarios
    )

# ==========================================
# EJECUTAR
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)