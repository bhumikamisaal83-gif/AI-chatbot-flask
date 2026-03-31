from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 🔥 Fixes OPTIONS /chat issue

# Simple chatbot logic
def chatbot_response(user_msg):
    user_msg = user_msg.lower()

    if "hi" in user_msg or "hello" in user_msg:
        return "Hello! How can I help you?"
    elif "how are you" in user_msg:
        return "I'm just a bot, but I'm doing great!"
    elif "bye" in user_msg:
        return "Goodbye! Have a nice day!"
    else:
        return "Sorry, I didn't understand that."

# API route
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_msg = data.get("message")

    print("User:", user_msg)  # shows in terminal

    reply = chatbot_response(user_msg)

    return jsonify({"reply": reply})

# Run server
if __name__ == '__main__':
    app.run(debug=True)