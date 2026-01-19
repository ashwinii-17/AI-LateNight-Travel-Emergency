from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import openai
import os

app = Flask(__name__)
CORS(app)

# Set your OpenAI API key (or use environment variable)
openai.api_key = os.getenv("OPENAI_API_KEY", "YOUR_OPENAI_API_KEY")

# Serve Home Page
@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

# Serve Chat Page
@app.route('/chat')
def chat():
    return send_from_directory('.', 'chat.html')

# Serve CSS and JS files from same folder
@app.route('/<path:filename>')
def serve_file(filename):
    return send_from_directory('.', filename)

# AI Chat API
@app.route('/ask', methods=['POST'])
def ask_ai():
    data = request.get_json()
    user_message = data.get('message', '')

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful AI travel safety assistant. Reply with clear, practical advice for any travel emergency."},
                {"role": "user", "content": user_message}
            ],
            max_tokens=150,
            temperature=0.7
        )
        reply = response['choices'][0]['message']['content'].strip()
    except Exception as e:
        print("OpenAI error:", e)
        reply = "Sorry, I couldn't process your request. Please try again."

    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(debug=True)
