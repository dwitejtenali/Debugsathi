import os
import json
from flask import Flask, request, jsonify, render_template
from google import genai

app = Flask(__name__)
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-3.5-flash-lite"

PROMPT = """You are DebugSathi, a patient mentor for students.
A student shared this code and error. Reply ONLY with JSON, no markdown, with these keys:
- "explanation": what went wrong and why, in simple {language}, 3-4 sentences. Keep English technical terms in parentheses.
- "fixed_code": the corrected code as a string.
- "concept": a short mini-lesson about the underlying concept, in {language}.
- "quiz": a list of exactly 3 objects, each with "question", "options" (4 strings), and "answer_index" (0-3).

Student's code:
{code}

Error message:
{error}
"""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/debug", methods=["POST"])
def debug():
    data = request.get_json()
    code = data.get("code", "")
    error = data.get("error", "")
    language = data.get("language", "English")

    prompt = PROMPT.format(language=language, code=code, error=error)
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )
    return jsonify(json.loads(response.text))


if __name__ == "__main__":
    app.run(debug=True)