"""
FYP Insight System - Chatbot UI
"""
from __future__ import annotations
from typing import List, Dict, Iterator
import gradio as gr
from rag.rag_chat import answer_question
from styles import CUSTOM_CSS, LOGO_BASE64

def respond(message: str, history: List[Dict[str, str]]) -> Iterator[tuple[str, List[Dict[str, str]]]]:
    """Handle chat interaction with loading indicator."""
    history = history or []
    history.append({"role": "user", "content": message})
    yield "", history  # Display user message immediately
    
    history.append({"role": "assistant", "content": ""})  # Trigger loading animation
    yield "", history
    
    chat_history = [
        (history[i]["content"], history[i + 1]["content"])
        for i in range(0, len(history) - 2, 2)  # Up to before the pending assistant
        if history[i]["role"] == "user" and history[i + 1]["role"] == "assistant"
    ]
    answer = answer_question(question=message, chat_history=chat_history)
    
    history[-1]["content"] = answer
    yield "", history

def get_header_html():
    """Generate header HTML."""
    logo = f'<img src="{LOGO_BASE64}" alt="Logo">' if LOGO_BASE64 else ''
    return f'<div id="logo-container">{logo}</div><h1>FYP INSIGHT SYSTEM</h1>'

with gr.Blocks(title="FYP Insight") as demo:
    gr.HTML(get_header_html(), elem_id="header-section")
    
    with gr.Column(elem_id="main-container"):
        with gr.Column(elem_id="chat-container"):
            clear = gr.Button("Clear", elem_id="clear-btn")
            chatbot = gr.Chatbot(elem_id="chatbot", height=380, show_label=False)
        
        with gr.Group(elem_id="input-wrapper"):
            with gr.Row(elem_id="input-inner"):
                msg = gr.Textbox(
                    placeholder="Ask anything about FYP...",
                    show_label=False,
                    elem_id="input-box",
                    lines=1,
                    scale=20
                )
                send = gr.Button("⮞", elem_id="send-btn", scale=1)

    msg.submit(respond, [msg, chatbot], [msg, chatbot])
    send.click(respond, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: [], None, chatbot)

demo.queue()

if __name__ == "__main__":
    demo.launch(server_port=7860, css=CUSTOM_CSS)