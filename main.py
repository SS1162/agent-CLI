import os
from pathlib import Path
import gradio as gr
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

PROMPT_FILE = Path(__file__).parent / "prompt_level_3.md"
SYSTEM_PROMPT = PROMPT_FILE.read_text(encoding="utf-8")


def natural_language_to_cli(user_input: str) -> str:
    """Convert natural language instruction to a CLI command using an LLM."""
    if not user_input.strip():
        return ""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input.strip()},
        ],
        temperature=0,
        max_tokens=200,
    )
    return response.choices[0].message.content.strip()


# ── Gradio UI ──────────────────────────────────────────────────────────────────

with gr.Blocks(title="CLI Agent") as demo:
    gr.Markdown(
        """
        # 🖥️ CLI Agent
        ### המר הוראה בשפה טבעית לפקודת טרמינל
        הקלד הוראה בעברית או באנגלית וקבל את פקודת ה-CLI המתאימה.
        """
    )

    with gr.Row():
        with gr.Column():
            instruction = gr.Textbox(
                label="📝 הוראה בשפה טבעית",
                placeholder='לדוגמה: "מה כתובת ה-IP של המחשב שלי"',
                lines=3,
            )
            submit_btn = gr.Button("המר לפקודה ⚡", variant="primary")

        with gr.Column():
            cli_output = gr.Textbox(
                label="💻 פקודת CLI",
                lines=3,
                interactive=False,
            )

    gr.Examples(
        examples=[
            ["מה כתובת ה-IP של המחשב שלי"],
            ["אני רוצה למחוק את כל הקבצים עם סיומת .tmp בתיקייה downloads"],
            ["לסדר את רשימת הקבצים לפי גודל מהגדול לקטן"],
            ["איזה תהליכים רצים כרגע במערכת"],
            ["תראה לי כמה מקום פנוי בדיסק"],
            ["מה הגרסה של פייתון מותקנת"],
            ["צור תיקייה חדשה בשם projects בדסקטופ"],
        ],
        inputs=instruction,
    )

    submit_btn.click(fn=natural_language_to_cli, inputs=instruction, outputs=cli_output)
    instruction.submit(fn=natural_language_to_cli, inputs=instruction, outputs=cli_output)


if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft())
