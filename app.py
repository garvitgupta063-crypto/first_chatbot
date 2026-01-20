import os
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
from club_data import CLUB_CONTEXT

# Load API key
load_dotenv()

app = Flask(__name__)

# Initialize Groq Client
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message")
    
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    try:
        # Create the chat completion using Groq
        chat_completion = client.chat.completions.create(
            messages=[
                # System prompt injects the Club Data
                {
                    "role": "system",
                    "content": f"{CLUB_CONTEXT}\n\nKeep answers concise and friendly. Use emojis where appropriate."
                },
                # User's actual question
                {
                    "role": "user",
                    "content": user_message,
                }
            ],
            model="llama-3.1-8b-instant", # Very fast model suitable for chatbots
            temperature=0.5,
        )
        
        bot_reply = chat_completion.choices[0].message.content
        return jsonify({"reply": bot_reply})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"reply": "Sorry, I'm having trouble connecting to the club database right now."})

if __name__ == '__main__':
    app.run(debug=True)