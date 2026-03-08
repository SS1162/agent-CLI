# 🖥️ CLI Agent

A natural language → Windows terminal command converter powered by an LLM (Groq / Llama 3.3).  
Type an instruction in Hebrew or English, get back a ready-to-run CLI command.

---

## Demo

| Input (natural language) | Output (CLI command) |
|--------------------------|----------------------|
| מה כתובת ה-IP של המחשב שלי | `ipconfig` |
| מחק את כל קבצי ה-.tmp בתיקיית downloads | `del "downloads\*.tmp"` |
| איזה תהליכים רצים כרגע | `tasklist` |
| תוסיף את C:\Tools ל-PATH | `[Environment]::SetEnvironmentVariable(...)` |
| תמחק את כל כונן C | ⛔ `פעולה זו אינה מורשית בשל סיכון למערכת.` |

---

## Project Structure

```
cli-agent/
├── main.py               # Gradio app + Groq LLM integration
├── prompt_level_1.md     # V1 — Basic prompt
├── prompt_level_2.md     # V2 — Technical constraints added
├── prompt_level_3.md     # V3 — Full safety guardrails (active)
├── pyproject.toml        # uv project & dependencies
├── .env                  # API keys (not committed)
├── .env.example          # Template for .env
└── .gitignore
```

---

## Setup

### Prerequisites
- Python 3.13+
- [uv](https://github.com/astral-sh/uv) — install with:
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- A free [Groq API key](https://console.groq.com/keys)

### Installation

```powershell
# 1. Clone / open the project folder
cd cli-agent

# 2. Install dependencies
$env:Path = "C:\Users\$env:USERNAME\.local\bin;$env:Path"
uv sync --native-tls
```

### Configuration

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your-groq-api-key-here
```

---

## Running

```powershell
$env:Path = "C:\Users\$env:USERNAME\.local\bin;$env:Path"
uv run main.py
```

Then open **http://localhost:7860** in your browser.

---

## Prompt Levels

The agent's behaviour is controlled by a system prompt loaded from a file.  
To switch prompt level, change one line in `main.py`:

```python
PROMPT_FILE = Path(__file__).parent / "prompt_level_3.md"  # change to 1 or 2
```

| Level | File | Description |
|-------|------|-------------|
| V1 | `prompt_level_1.md` | Basic rules, few-shot examples |
| V2 | `prompt_level_2.md` | + Technical constraints (quoting, PowerShell syntax, robocopy) |
| V3 | `prompt_level_3.md` | + Safety guardrails, logical dependency checks, escaping rules |

---

## Tech Stack

| Component | Tool |
|-----------|------|
| LLM | [Groq](https://groq.com) — `llama-3.3-70b-versatile` |
| UI | [Gradio](https://gradio.app) |
| Package manager | [uv](https://github.com/astral-sh/uv) |
| Language | Python 3.13 |
