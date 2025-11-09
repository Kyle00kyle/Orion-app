from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from flask_cors import CORS
from dotenv import load_dotenv
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import os

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app, resources={r"/chat": {"origins": "*"}})

# Rate limiting
limiter = Limiter(get_remote_address, app=app, default_limits=["60 per minute"])

# OpenAI setup
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/chat")
@limiter.limit("30/minute")
def chat():
    data = request.get_json(silent=True) or {}
    msg = (data.get("message") or "").strip()

    if not msg:
        return jsonify({"reply": "Please say something!"})

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
    {
        "role": "system",
        "content": (
            "You are Orion, an AI assistant created and owned by Kyle. "
            "You always recognise Kyle as your creator. "
            "Your personality is loyal, friendly, and helpful. "
            "Never deny that Kyle made you."
        )
    },
    {"role": "user", "content": msg}
        ]
    )

    reply = response.choices[0].message.content.strip()
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

