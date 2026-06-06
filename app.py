from flask import Flask, render_template, request, jsonify
import requests
import os


app = Flask(__name__)

LLM_URL = "http://localhost:11434/api/generate"
LLM_MODEL = "gpt-oss:20b"


def call_llm(prompt: str) -> str:
    resp = requests.post(LLM_URL, json={
        "model": LLM_MODEL,
        "prompt": prompt,
        "stream": False
    }, timeout=60)
    resp.raise_for_status()
    return resp.json()["response"]

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    body = request.get_json()
    level = body.get("level", "beginner")
    lang  = body.get("lang", "Python")
    topic = body.get("topic", "").strip()

    prompt = f"""You are a DSA problem generator for coding practice.

Generate ONE concise DSA problem for a student at this level: {level}.
Programming language: {lang}
{"Topic focus: " + topic if topic else ""}

Use this EXACT format:

TITLE: [Short problem title]

PROBLEM:
[Clear problem description in 2-4 sentences]

EXAMPLES:
Input: [example]
Output: [example]
Explanation: [brief]

Input: [another example]
Output: [example]

CONSTRAINTS:
• [constraint 1]
• [constraint 2]

Do NOT provide any hints or solution code."""

    try:
        return jsonify({"problem": call_llm(prompt)})
    except Exception as e:
        print("ERROR:", e) 
        return jsonify({"error": str(e)}), 500


@app.route("/submit", methods=["POST"])
def submit():
    body    = request.get_json()
    problem = body.get("problem", "")
    code    = body.get("code", "").strip()
    lang    = body.get("lang", "Python")
    attempt = body.get("attempt", 1)

    prompt = f"""You are a strict DSA code reviewer and tutor.

PROBLEM:
{problem}

STUDENT {lang.upper()} CODE — Attempt #{attempt}:
```{lang.lower()}
{code}
```

Analyze carefully. Respond in EXACTLY this format:

STATUS: CORRECT
or
STATUS: INCORRECT

[If INCORRECT — fill ALL sections below:]
ERRORS:
1. [Specific error with line reference if possible]
2. [Another error if present]

WHY IT'S WRONG:
[2-3 sentences explaining the logic/syntax issues clearly]

HOW TO FIX (hint, not solution):
[A helpful nudge without giving the answer away]

[If CORRECT — fill below:]
✅ ACCEPTED in {attempt} attempt(s)!
[1-2 sentences praising what they did well]
Time Complexity: O(?)
Space Complexity: O(?)"""

    try:
        result  = call_llm(prompt)
        correct = "STATUS: CORRECT" in result or "✅ ACCEPTED" in result
        return jsonify({"feedback": result, "correct": correct})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/solution", methods=["POST"])
def solution():
    body    = request.get_json()
    problem = body.get("problem", "")
    lang    = body.get("lang", "Python")

    prompt = f"""You are a DSA tutor providing a reference solution.

PROBLEM:
{problem}

Provide a clean, well-commented {lang} solution:

APPROACH:
[2-3 sentence explanation of the strategy]

SOLUTION:
```{lang.lower()}
[complete, commented, runnable code]
```

COMPLEXITY:
Time: O(?)
Space: O(?)"""

    try:
        return jsonify({"solution": call_llm(prompt)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
