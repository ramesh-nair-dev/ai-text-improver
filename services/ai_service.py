import ollama
from utils.prompt_builder import build_prompt

# This module contains a function to improve text using the Ollama API.
def improve_text(text:str,style:str) -> str:
    prompt = build_prompt(text, style)
    response = ollama.chat(
        model="phi3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]
