# AI Text Improver

A simple and handy tool to make your writing clearer, polished, and professional—or friendly, short, or detailed—using AI.

Built with **Streamlit** and a local AI model (**Ollama phi3**), it’s fast, free, and runs right on your machine.

---

## Features

* Improve text clarity, tone, and style
* Four styles available: Professional, Friendly, Short, Detailed
* Minimal, clean UI—just type, click, and get improved text
* Works offline with local AI (no API key needed)

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/ai-text-improver.git
cd ai-text-improver
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Ollama and the model

Download Ollama: [https://ollama.com](https://ollama.com)
Run the phi3 model:

```bash
ollama run phi3
```

### 4. Run the app

```bash
streamlit run app.py
```

Open your browser, enter some text, select a style, and click “Improve Text”.

---

## Example

**Input:**

```
today i will be working from home due to weakness
```

**Output (Professional style):**

```
I’ll be working from home today as I’m feeling unwell.
```

---

## Project Structure

```
ai-text-improver/
├── app.py                 # Main Streamlit UI
├── services/
│   └── ai_service.py      # Handles AI calls
├── utils/
│   └── prompt_builder.py  # Builds clean prompts for AI
├── requirements.txt       # Python dependencies
├── README.md              # Project overview
└── .gitignore             # Files to ignore in git
```

---

## Notes

* This project is beginner-friendly but uses **clean, professional code structure**.
* Perfect to showcase in your **freelance portfolio**.
* You can extend it with more AI models, extra styles, or deployment online.
