from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os 

app = Flask(__name__, static_folder='static', template_folder='templates') # Create a Flask application instance
def init_db():
    conn = sqlite3.connect("formulario.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS mensajes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        telefono TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/") # Define a route for the root URL
def index():
    return render_template("index.html")

@app.route("/grid")
def grid():
    return render_template("grid.html")

@app.route("/productos")
def productos():
    return render_template("productos.html")

@app.route("/flex", methods=["GET", "POST"]) 
def flex():
    print("Accediendo a /flex")
    if request.method == "POST":
        # print("método POST recibido")
        nombre = request.form.get("nombre")
        telefono = request.form.get("telefono")
        print(f"Nombre: {nombre}, Teléfono: {telefono}")
        if nombre and telefono:
            try:

                conn = sqlite3.connect("formulario.db")
                cursor = conn.cursor()
                cursor.execute("INSERT INTO mensajes (nombre, telefono) VALUES (?, ?)", (nombre, telefono))
                conn.commit()
                conn.close()
                print("guardados")
            except Exception as e:
                print("Error al guardar en la base de datos:", e)
        else:
            print("formualario incompleto.")
            return redirect(url_for("no tengo"))
        return redirect(url_for("flex"))

    return render_template("flex.html")

if __name__ == "__main__":
    app.run(debug=True) # Run the application in debug mode