from __future__ import annotations

import gradio as gr

from rag.rag_chat import answer_question


def respond(message: str, history: list):
    """Handle chat interaction with Gradio messages format."""
    history = history or []
    
    # Convert Gradio's messages format to tuples for our RAG function
    chat_history = [
        (history[i]["content"], history[i + 1]["content"])
        for i in range(0, len(history) - 1, 2)
        if history[i]["role"] == "user" and history[i + 1]["role"] == "assistant"
    ]
    
    answer = answer_question(question=message, chat_history=chat_history)
    
    # Return in Gradio messages format
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": answer})
    
    return "", history


custom_css = """
.gradio-container {
    max-width: 100% !important;
    padding: 0 !important;
}

#main-container {
    display: flex;
    flex-direction: column;
    height: 100vh;
    max-height: 100vh;
}

#title-bar {
    background: #110E15;
    padding: 20px 40px;
    text-align: center;
}

#title-bar h1 {
    margin: 0;
    font-size: 1.8rem;
    font-weight: 600;
    font-family: 'Inter', 'Segoe UI', 'Roboto', sans-serif;
    letter-spacing: -0.02em;
}

#chat-area {
    flex: 1;
    overflow: hidden;
    padding: 20px 40px;
    background: #110E15;
}

#chatbot {
    height: 100% !important;
    border: none !important;
    background: #211720 !important;
}

#input-area {
    background: #110E15;
    padding: 20px 40px;
    border-top: 1px solid #333;
}

#input-row {
    display: flex;
    gap: 10px;
    max-width: 1400px;
    margin: 0 auto;
}

#input-box textarea {
    border: 1px solid #444 !important;
    border-radius: 8px !important;
    padding: 12px !important;
    font-size: 1rem !important;
    background: #1a1a1a !important;
    color: #FFFFFF !important;
}

#input-box textarea:focus {
    border-color: #666 !important;
    outline: none !important;
}

#send-btn, #clear-btn {
    border-radius: 8px !important;
    padding: 12px 24px !important;
    font-size: 1rem !important;
    min-width: 100px !important;
}

#send-btn {
    background: #2c2c2c !important;
    color: white !important;
}

#clear-btn {
    background: #1a1a1a !important;
    border: 1px solid #444 !important;
    color: #ffffff !important;
}
"""

# Gradio 6.x compatible setup
with gr.Blocks(fill_height=True) as demo:
    with gr.Column(elem_id="main-container"):
        with gr.Row(elem_id="title-bar"):
            gr.Markdown("# FYP Insight System")
        
        with gr.Row(elem_id="chat-area"):
            chatbot = gr.Chatbot(
                elem_id="chatbot",
                show_label=False,
                container=False,
            )
        
        with gr.Row(elem_id="input-area"):
            with gr.Row(elem_id="input-row"):
                msg = gr.Textbox(
                    placeholder="Type your question here...",
                    show_label=False,
                    scale=8,
                    container=False,
                    elem_id="input-box"
                )
                send = gr.Button("Send", elem_id="send-btn", scale=1)
                clear = gr.Button("Clear", elem_id="clear-btn", scale=1)

    msg.submit(respond, [msg, chatbot], [msg, chatbot])
    send.click(respond, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: [], None, chatbot)

if __name__ == "__main__":
    demo.launch(css=custom_css, theme=gr.themes.Soft(primary_hue="slate", neutral_hue="slate"))
