# 🚀 AI DSA Practice Platform

An AI-powered Data Structures and Algorithms (DSA) learning platform that generates coding problems, reviews user submissions, and provides guided solutions using a locally hosted Large Language Model (LLM).

Built with **Flask**, **Ollama**, and **GPT-OSS 20B**, the platform acts as a personalized coding tutor that adapts to different difficulty levels and programming languages.

---

# ✨ Features

* AI-generated DSA problems
* Beginner, Intermediate, and Advanced difficulty levels
* Topic-specific problem generation
* Multi-language support
* AI-powered code review
* Feedback on incorrect submissions
* Guided hints without revealing answers
* Reference solutions on demand
* Complexity analysis (Time & Space)
* Local LLM execution using Ollama

---

# 🏗️ Architecture

```text
Frontend (HTML/CSS/JS)
          │
          ▼
      Flask API
          │
          ▼
     Ollama Server
          │
          ▼
      GPT-OSS 20B
```

---

# 📂 Project Structure

```text
project/
│
├── app.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── requirements.txt
│
└── README.md
```

---

# 🎯 How It Works

### 1. Generate Problem

The user selects:

* Difficulty level
* Programming language
* Optional DSA topic

The AI generates a coding problem with:

* Title
* Problem statement
* Examples
* Constraints

---

### 2. Submit Solution

The user writes code and submits it.

The AI evaluates:

* Logic correctness
* Syntax issues
* Edge cases
* Time complexity
* Space complexity

and provides constructive feedback.

---

### 3. Request Solution

If needed, the platform generates:

* Approach explanation
* Complete solution
* Complexity analysis

---

# 🛠️ Tech Stack

### Backend

* Python
* Flask
* Requests

### AI Layer

* Ollama
* GPT-OSS 20B

### Frontend

* HTML
* CSS
* JavaScript

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/GANESH-NADKARNI/ai-dsa-practice-platform.git
cd ai-dsa-practice-platform
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download and install Ollama.

Pull the GPT-OSS model:

```bash
ollama pull gpt-oss:20b
```

---

# Run Ollama

```bash
ollama serve
```

Verify:

```bash
curl http://localhost:11434/api/tags
```

---

# Run Application

```bash
python app.py
```

The Flask server starts at:

```text
http://127.0.0.1:5000
```

---

# API Endpoints

## Generate Problem

```http
POST /generate
```

Request:

```json
{
  "level": "beginner",
  "lang": "Python",
  "topic": "Arrays"
}
```

---

## Submit Solution

```http
POST /submit
```

Request:

```json
{
  "problem": "...",
  "code": "...",
  "lang": "Python",
  "attempt": 1
}
```

---

## Get Reference Solution

```http
POST /solution
```

Request:

```json
{
  "problem": "...",
  "lang": "Python"
}
```

---

# Example Workflow

1. Select difficulty level.
2. Generate a DSA problem.
3. Write a solution.
4. Submit code for review.
5. Receive AI feedback.
6. Improve the solution.
7. Request the official solution if needed.

---

# Future Improvements

* User authentication
* Progress tracking
* Problem history
* Difficulty adaptation
* Contest mode
* Leaderboards
* Code execution sandbox
* Multiple LLM support
* Interview simulation mode
* Personalized learning roadmap

---

# 👨‍💻 Author

Ganesh Nadkarni

A local AI-powered coding tutor designed to help students practice Data Structures and Algorithms through interactive problem solving and intelligent feedback.
