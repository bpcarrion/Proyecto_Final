from flask import Flask, render_template, request, redirect, jsonify
from database import get_connection

# Instanciar flask
app = Flask(__name__)

# ---------------- RUTAS PARA ESTUDIANTES ----------------

@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM estudiantes ORDER BY id")
    estudiantes = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("index.html", estudiantes=estudiantes)

@app.route("/guardar_estudiante", methods=["POST"])
def guardar_estudiante():
    nombre = request.form["nombre"]
    apellido = request.form["apellido"]
    edad = request.form["edad"]
    correo = request.form["correo"]  # Nuevo campo

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO estudiantes (nombre, apellido, edad, correo) VALUES (%s, %s, %s, %s)",
        (nombre, apellido, edad, correo)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/")

@app.route("/editar_estudiante/<int:id>")
def editar_estudiante(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM estudiantes WHERE id = %s", (id,))
    estudiante = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template("editar_estudiante.html", estudiante=estudiante)

@app.route("/actualizar_estudiante/<int:id>", methods=["POST"])
def actualizar_estudiante(id):
    nombre = request.form["nombre"]
    apellido = request.form["apellido"]
    edad = request.form["edad"]
    correo = request.form["correo"]  # Nuevo campo

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE estudiantes SET nombre = %s, apellido = %s, edad = %s, correo = %s WHERE id = %s",
        (nombre, apellido, edad, correo, id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/")

@app.route("/eliminar_estudiante/<int:id>")
def eliminar_estudiante(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM estudiantes WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/")

# ---------------- RUTAS PARA NOTAS ----------------

@app.route("/notas")
def ver_notas():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT n.id, e.nombre, e.apellido, n.materia, n.nota
        FROM notas n
        JOIN estudiantes e ON n.estudiante_id = e.id
        ORDER BY n.id
    """)
    notas = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("notas.html", notas=notas)

@app.route("/guardar_nota", methods=["POST"])
def guardar_nota():
    estudiante_id = request.form["estudiante_id"]
    materia = request.form["materia"]
    nota = request.form["nota"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notas (estudiante_id, materia, nota) VALUES (%s, %s, %s)",
        (estudiante_id, materia, nota)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/notas")

@app.route("/editar_nota/<int:id>")
def editar_nota(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM notas WHERE id = %s", (id,))
    nota = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template("editar_nota.html", nota=nota)

@app.route("/actualizar_nota/<int:id>", methods=["POST"])
def actualizar_nota(id):
    estudiante_id = request.form["estudiante_id"]
    materia = request.form["materia"]
    nota = request.form["nota"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE notas SET estudiante_id = %s, materia = %s, nota = %s WHERE id = %s",
        (estudiante_id, materia, nota, id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/notas")

@app.route("/eliminar_nota/<int:id>")
def eliminar_nota(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notas WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect("/notas")

# ---------------- RUTAS FORMATO JSON ----------------

# Ruta 1: Todos los estudiantes con correo
@app.route("/json/estudiantes")
def json_estudiantes():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, apellido, edad, correo FROM estudiantes ORDER BY id")
    lista = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(lista)

# Ruta 2: Todas las notas con datos del estudiante
@app.route("/json/notas")
def json_notas():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT n.id, e.nombre, e.apellido, n.materia, n.nota
        FROM notas n
        JOIN estudiantes e ON n.estudiante_id = e.id
        ORDER BY n.id
    """)
    lista = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(lista)

if __name__ == "__main__":
    app.run(debug=True)