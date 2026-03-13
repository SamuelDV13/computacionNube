import os
from flask import Flask

app = Flask(__name__)

# Se requiere '/' para definir la ruta raíz
@app.route('/')
def hello_world():
    # Agregué los brackets < > para que el navegador lo interprete como HTML
    return '<h1>Hola desde PaaS!</h1><p>Esta app fue desplegada automáticamente.</p>'

if __name__ == '__main__':
    # Render asigna un puerto dinámico, esto ayuda a que la app lo encuentre
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
