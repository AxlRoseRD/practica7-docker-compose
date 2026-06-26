from flask import Flask
import mysql.connector
import time

app = Flask(__name__)

def conectar():
    while True:
        try:
            conexion = mysql.connector.connect(
                host="db",
                user="root",
                password="1234",
                database="practica"
            )
            return conexion
        except:
            print("Esperando MySQL...")
            time.sleep(3)

@app.route("/")
def hola():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT NOW();")
    fecha = cursor.fetchone()[0]
    conexion.close()

    return f"<h1>Hola Mundo desde Docker</h1><p>Conectado a MySQL correctamente.</p><p>Fecha BD: {fecha}</p>"

app.run(host="0.0.0.0", port=5000)