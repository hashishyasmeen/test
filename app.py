import gradio as gr
import os

def greet(name):
    return "Hello " + name + "! Welcome to Gradio."

demo = gr.Interface(
    fn=greet,
    inputs="text",
    outputs="text",
    title="Simple Greeting App",
    description="Enter your name and get a greeting message.",
    examples=[["John"], ["Jane"], ["Jordan"]]
)

demo.launch()
#demo.launch(
#    server_name="0.0.0.0",
#    server_port=int(os.environ.get("PORT", 7860))
#)
