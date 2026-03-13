from flask import Flask
app = Flask(__name__)

@app.route('')
def hello_world()
    return 'h1Hola desde PaaS!h1pEsta app fue desplegada automáticamente.p'

if __name__ == '__main__'
    app.run()