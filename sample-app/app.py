from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    return render_template(
        "index.html",
        cpu="35%",
        memoria="71%",
        conexiones="124",
        estado="ONLINE",
        fecha=fecha
    )

if __name__=="__main__":
    app.run(
        host="0.0.0.0",
        port=7777
    )
