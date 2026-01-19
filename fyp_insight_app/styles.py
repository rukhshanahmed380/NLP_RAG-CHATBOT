import base64
from pathlib import Path

def get_logo_base64() -> str:
    """Load logo as base64 data URI."""
    logo_path = Path(__file__).parent / "logo.png"
    if logo_path.exists():
        with open(logo_path, "rb") as f:
            return f"data:image/png;base64,{base64.b64encode(f.read()).decode()}"
    return ""

LOGO_BASE64 = get_logo_base64()

CUSTOM_CSS = """
/* Background */
body, .gradio-container, .main, .contain {
    background: #222831 !important;
}
footer { display: none !important; }

/* Header */
#header-section {
    text-align: center;
    padding: 20px 0 16px;
}
#logo-container {
    display: flex;
    justify-content: center;
    margin-bottom: 10px;
}
#logo-container img {
    width: 120px !important;
    height: auto !important;
    border-radius: 14px;
}
#header-section h1 {
    margin: 0;
    font-size: 1.6rem !important;
    font-weight: 600;
    background: linear-gradient(90deg, #a78bfa, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Main container */
#main-container {
    max-width: 900px !important;
    margin: 0 auto !important;
}

/* Chat container */
#chat-container {
    position: relative !important;
    display: block !important;
}

/* Clear button - inside chat bottom right */
#clear-btn {
    position: absolute !important;
    right: 20px !important;
    bottom: 20px !important;
    z-index: 100 !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: #888 !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    padding: 6px 12px !important;
    min-width: auto !important;
    max-width: fit-content !important;
    width: auto !important;
    cursor: pointer !important;
    text-transform: lowercase !important;
}
#clear-btn:hover {
    color: #a78bfa !important;
}

/* Chat container */
#chatbot {
    background: #111 !important;
    border: 1px solid #222 !important;
    border-radius: 12px !important;
    height: 304px !important;
    width: 100% !important;
    box-sizing: border-box !important;
}

/* Remove borders from message containers */
#chatbot .message-wrap,
#chatbot .wrapper,
#chatbot > div {
    background: transparent !important;
    border: none !important;
}

/* User message */
#chatbot .user {
    background: #8b5cf6 !important;
    color: #fff !important;
    border: none !important;
    border-radius: 16px 16px 4px 16px !important;
    padding: 12px 16px !important;
}

/* Bot message */
#chatbot .bot {
    background: #252525 !important;
    color: #f0f0f0 !important;
    border: 1px solid #333 !important;
    border-radius: 16px 16px 16px 4px !important;
    padding: 12px 16px !important;
}

/* Hide all action buttons */
#chatbot button, #chatbot .icon-button {
    display: none !important;
}

/* Input wrapper - Gemini style */
#input-wrapper {
    background: #2a2a2a !important;
    border: 1px solid #3a3a3a !important;
    border-radius: 28px !important;
    padding: 2px 18px 2px 24px !important;
    margin: 18px 0 0 0 !important;
    width: 100% !important;
    box-sizing: border-box !important;
}
#input-wrapper:focus-within {
    border-color: #8b5cf6 !important;
}
#input-inner {
    display: flex !important;
    align-items: center !important;
    gap: 0 !important;
    background: transparent !important;
}
#input-box {
    flex: 1 !important;
    background: transparent !important;
}
#input-box textarea {
    background: transparent !important;
    border: none !important;
    padding: 0 0 0 8px !important;
    color: #fff !important;
    font-size: 1rem !important;
    line-height: 32px !important;
    min-height: 32px !important;
    max-height: 32px !important;
    resize: none !important;
    overflow: hidden !important;
    width: 100% !important;
}
#input-box textarea::-webkit-scrollbar {
    display: none !important;
}
#input-box textarea:focus {
    outline: none !important;
    box-shadow: none !important;
}
#input-box textarea::placeholder {
    color: #888 !important;
    line-height: 32px !important;
}

/* Send button - inside input */
#send-btn {
    background: transparent !important;
    border: none !important;
    padding: 6px 28px 6px 16px !important;
    font-size: 1.2rem !important;
    color: #fff !important;
    cursor: pointer !important;
    min-width: 40px !important;
    max-width: 40px !important;
}
#send-btn:hover {
    color: #ccc !important;
}
"""