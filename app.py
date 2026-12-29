from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES, profile_header_html
from dotenv import load_dotenv
import gradio as gr
import os

load_dotenv(override=True)

MODEL_NAME = "nvidia/nemotron-3.5-super-vl:free"

openai_api_key = os.getenv("OPENROUTER_API_KEY")

MODEL_NAME = "nvidia/nemotron-3.5-super-vl:free"
openai = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=openai_api_key,
)

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


def chat(message, history):
    messages = system + history + [{"role": "user", "content": message}]
    response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    return response.choices[0].message.content


if __name__ == "__main__":
    with gr.Blocks(css=CSS, js=JS, theme=gr.themes.Base()) as demo:
        gr.HTML(profile_header_html())
        gr.ChatInterface(
            chat,
            examples=EXAMPLES,
            chatbot=gr.Chatbot(show_label=False,buttons=[]),
        )
    demo.launch(allowed_paths=["assets"],  server_name="0.0.0.0",server_port=int(os.environ.get("PORT", 7860)))  # if using a local avatar image
