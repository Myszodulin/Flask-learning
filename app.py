from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>Hello World</h1>"

@app.route('/siema')
def siema():
    return "<h1>Siema Świecie</h1>"

@app.route('/witaj/<imie>')
def witaj(imie):
    return f"Witaj {imie}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5555, debug=True )