import gradio as gr
import os

def analyze_text(text):
    words = text.split()
    word_count = len(words)
    character_count = len(text)
    sentence_count = text.count(".") + text.count("!") + text.count("?")

    result = f"""
Word Count: {word_count}
Character Count: {character_count}
Sentence Count: {sentence_count}
"""

    return result

demo = gr.Interface(
    fn=analyze_text,
    inputs=gr.Textbox(
        lines=5,
        label="Enter Text",
        placeholder="Type or paste your text here..."
    ),
    outputs=gr.Textbox(
        label="Text Analysis Result"
    ),
    title="Simple Text Analyzer",
    description="Enter any text and this app will count words, characters, and sentences.",
    examples=[
        ["Python is easy to learn. Gradio makes Python apps simple."],
        ["Welcome to CISC121! Today we are learning Gradio."]
    ]
)
#demo.launch()
demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
