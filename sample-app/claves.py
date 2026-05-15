from flask import Flask, request
import sqlite3
import hashlib

app = Flask(__name__)

conexion = sqlite3.connect(
    "usuarios.db",
    check_same_thread=False
)

cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
usuario TEXT,
password TEXT
)
""")

conexion.commit()


def generar_hash(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


usuarios=[

("Gedeon","gedeon123"),
("Juan","juan456")

]

for usuario,password in usuarios:

    cursor.execute(
    "SELECT * FROM usuarios WHERE usuario=?",
    (usuario,)
    )

    existe=cursor.fetchone()

    if not existe:

        cursor.execute(
        "INSERT INTO usuarios VALUES (?,?)",
        (
        usuario,
        generar_hash(password)
        )
        )

conexion.commit()


@app.route('/')

def home():

    return '''

    <h1>Sistema de Control de Credenciales</h1>

    <p>Servidor activo</p>

    '''


@app.route('/login')

def login():

    usuario=request.args.get("usuario")

    password=request.args.get("password")

    password_hash=generar_hash(password)

    cursor.execute(
    "SELECT * FROM usuarios WHERE usuario=? and password=?",
    (
    usuario,
    password_hash
    )
    )

    resultado=cursor.fetchone()

    if resultado:

        return "Acceso Correcto"

    return "Acceso Denegado"


if __name__=="__main__":

    app.run(
        host='0.0.0.0',
        port=5000
    )
