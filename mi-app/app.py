import os
from flask import Flask, render_template, jsonify, request

app = Flask(__name__, static_folder='static', template_folder='templates')
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'cambiame_para_produccion')

@app.route('/')
def index():
    # Renderiza la página principal
    return render_template('index.html')

# Ejemplo de API POST para recibir datos desde JS
@app.route('/api/submit', methods=['POST'])
def submit():
    data = request.json or {}
    nombre = data.get('nombre', '')
    # Aquí iría lógica: guardar en BD, enviar email, etc.
    return jsonify({'status': 'ok', 'mensaje': f'Hola {nombre}'}), 200

# Para Render u otros hosts, usar puerto de env var
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    # debug = False en producción
    app.run(host='0.0.0.0', port=port)
