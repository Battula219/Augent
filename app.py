from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from groq import Groq

# ---------------- LOAD ENV ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

app = Flask(__name__)

API_KEY = os.getenv("GROQ_API_KEY")

print("Loaded GROQ Key:", API_KEY[:10] + "..." if API_KEY else "NOT FOUND")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

client = Groq(api_key=API_KEY)

# ---------------- ROUTES ----------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def get_bot_response():
    data = request.get_json()
    user_msg = data.get("msg", "").strip()

    print("User asked:", user_msg)

    if not user_msg:
        return jsonify({"reply": "Please type something 🙂"})

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are Navati chatbot assistant. Be friendly, helpful and short."},
                {"role": "user", "content": user_msg}
            ],
            temperature=0.7,
            max_tokens=200,
        )

        reply = completion.choices[0].message.content.strip()

    except Exception as e:
        print("AI Error FULL:", repr(e))
        reply = "Sorry 😅 I'm having trouble connecting to AI right now."

    return jsonify({"reply": reply})


# ---------------- RUN ----------------

if __name__ == "__main__":
    app.run(debug=True, port=5001)
