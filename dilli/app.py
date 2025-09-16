from flask import Flask, request, jsonify
from flask_cors import CORS
import re

# Import your AI logic (we'll define this in the next step)
from ai_logic import get_ai_response, check_for_crisis

app = Flask(__name__)
# CORS is needed to allow the frontend (on a different 'origin') to communicate with the backend
CORS(app) 

# This is a critical safety feature
CRISIS_MESSAGE = "It sounds like you're going through a very difficult time. Please reach out for help. You can connect with people who can support you by calling or texting 988 anytime in the US and Canada. In the UK, you can call 111. These services are free, confidential, and available 24/7."

@app.route('/chat', methods=['POST'])
def chat():
    # Get the user's message from the request
    data = request.get_json()
    user_message = data.get('message', '').lower()

    if not user_message:
        return jsonify({'error': 'No message received'}), 400

    # 1. Check for immediate crisis signals
    if check_for_crisis(user_message):
        return jsonify({'reply': CRISIS_MESSAGE})

    # 2. If no crisis, get a response from the AI model
    ai_reply = get_ai_response(user_message)
    
    return jsonify({'reply': ai_reply})

if __name__ == '__main__':
    # Run the app on localhost, port 5000
    app.run(host='0.0.0.0', port=5000, debug=True)