# DebugSathi

**A multilingual AI debugging mentor for students.**

Many students struggle with programming errors, especially when error messages are only in English. DebugSathi explains code errors in the student's own language (Telugu, Hindi, or English), shows the corrected code, teaches the concept behind the fix, and checks understanding with a short quiz.

Built for **PromptWars x Narayana**, Theme: GenAI & Developer Tools.

## Features

- **Explains errors in simple language**, with English technical terms kept in brackets
- **Shows the fixed code** so the student can compare
- **Teaches the concept** behind each error in a short mini-lesson
- **3-question quiz** that gives instant feedback, so students learn instead of copy-pasting

## Tech Stack

- Python and Flask (backend)
- Google Gemini API (`google-genai`) for explanations
- HTML, CSS, and JavaScript (frontend)

## How It Works

1. The student pastes their code and error message.
2. They choose a language (Telugu, Hindi, or English).
3. The Flask server sends a structured prompt to Gemini.
4. Gemini returns JSON with the explanation, fixed code, concept, and quiz.
5. The page displays the results.

## Setup

**1. Clone the repository**

```bash
git clone https://github.com/dwitejtenali/Debugsathi.git
cd Debugsathi
```

**2. Create a virtual environment and install packages**

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux
pip install flask google-genai
```

**3. Get a Gemini API key**

Create a free key at [Google AI Studio](https://aistudio.google.com/). Keep it private and never commit it to GitHub.

**4. Set your key and run the app**

```powershell
$env:GEMINI_API_KEY="your_key_here"   # Windows PowerShell
python app.py
```

Open **http://127.0.0.1:5000/** in your browser.

## Demo Example

- **Code:** `print("hi"`
- **Error:** `SyntaxError: '(' was never closed`
- **Language:** Telugu

## Project Structure

```
Debugsathi/
├── app.py                  # Flask server and Gemini integration
├── templates/
│   └── index.html          # Web page
├── test_gemini.py          # Quick test of the Gemini connection
├── test_debug.py           # Test request to the /debug endpoint
└── .gitignore
```

## Team

built solo by TENALI DWITEJ.