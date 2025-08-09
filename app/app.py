from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '<h1>¡Hola Mundo!</h1><p>Esta es una aplicación Python básica ejecutándose con Flask.</p>'

@app.route('/health')
def health_check():
    return {'status': 'healthy', 'message': 'La aplicación está funcionando correctamente'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)