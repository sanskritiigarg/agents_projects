from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr
import os

load_dotenv(override=True)

google_api_key = os.getenv("GOOGLE_API_KEY")
model = 'gemini-3.5-flash-lite'
gemini = OpenAI(api_key=google_api_key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
system_prompt =  [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]

def chat(message, history):
    history = [{"role": h["role"], "content": h["content"]} for h in history]
    prompt = system_prompt + history + [{"role": "user", "content": message}]
    result = gemini.chat.completions.create(
        model=model,
        messages=prompt,
        tools=tools,
    )

    while result.choices[0].finish_reason == "tool_calls":
        message = result.choices[0].message
        tool_calls = message.tool_calls
        tool_response = handle_tool_calls(tool_calls)
        prompt.append(message)
        prompt.extend(tool_response)
        result = gemini.chat.completions.create(
            model=model,
            messages=prompt,
            tools=tools,
        )

    return result.choices[0].message.content

if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        title="Digital Twin",
        description="Talk to my AI twin about my career",
        chatbot=gr.Chatbot(show_label=False),
        examples=EXAMPLES,
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())