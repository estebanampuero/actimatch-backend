import os
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

# ESTA ES LA LÍNEA MÁS IMPORTANTE PARA GUNICORN
app = Flask(__name__)

# Habilitar CORS para que tu frontend pueda hablar con este backend
CORS(app)

# Configurar la API de Gemini
try:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("La variable de entorno GEMINI_API_KEY no fue encontrada.")
    genai.configure(api_key=api_key)
except ValueError as e:
    print(f"ERROR: {e}")

# Configuración del modelo de Gemini
generation_config = {
  "temperature": 0.9,
  "top_p": 1,
  "top_k": 1,
  "max_output_tokens": 2048,
}
model = genai.GenerativeModel(model_name="gemini-1.5-flash",
                              generation_config=generation_config)

# Ruta de prueba
@app.route('/')
def index():
    return "¡El servidor del backend de Actimatch está funcionando!"

# Ruta para generar contenido
@app.route('/generate', methods=['POST'])
def generate_content():
    if not request.json or 'prompt' not in request.json:
        return jsonify({"error": "Petición inválida. Se necesita un 'prompt' en el cuerpo del JSON."}), 400

    try:
        user_prompt = request.json['prompt']
        response = model.generate_content(user_prompt)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"error": f"Ocurrió un error: {e}"}), 500

# Esta parte es para desarrollo local, Gunicorn no la usa
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)