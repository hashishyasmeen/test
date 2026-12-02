import gradio as gr
import os

def greet(name):
    return "Hello " + name + "! Welcome to Gradio."

demo = gr.Interface(
    fn=greet,
    inputs="text",
    outputs="text"
)

#demo.launch()
demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
