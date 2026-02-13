
import gradio as gr
from src.generation.answer import generate_answer

def chat(query):
    return generate_answer("context", query)

def launch_ui():
    gr.Interface(fn=chat, inputs="text", outputs="text").launch()
