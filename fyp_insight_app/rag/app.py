"""
FYP Insight System - Streamlit Chatbot UI
A RAG-powered academic support assistant for Final Year Projects.
"""

import streamlit as st
from pathlib import Path
import base64

from rag_chat import answer_question
from styles import CUSTOM_CSS


# ─────────────────────────────────────────────────────────────────────────────
# Page Configuration
# ─────────────────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="FYP Insight System",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed",
)


# ─────────────────────────────────────────────────────────────────────────────
# Custom CSS Styling
# ─────────────────────────────────────────────────────────────────────────────

def load_custom_css():
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# Logo Handling
# ─────────────────────────────────────────────────────────────────────────────

def get_logo_html():
    """
    Returns HTML for the logo. 
    Place your university logo as 'logo.png' or 'university.png' in the same directory as this file.
    """
    # Check for multiple possible logo filenames
    logo_dir = Path(__file__).parent
    possible_names = ["logo.png", "university.png", "logo.jpg", "university.jpg"]
    
    logo_path = None
    for name in possible_names:
        candidate = logo_dir / name
        if candidate.exists():
            logo_path = candidate
            break
    
    if logo_path:
        # Load and encode the logo image
        with open(logo_path, "rb") as f:
            logo_data = base64.b64encode(f.read()).decode()
        img_type = "jpeg" if logo_path.suffix.lower() in [".jpg", ".jpeg"] else "png"
        return f'<img src="data:image/{img_type};base64,{logo_data}" class="logo-img" alt="University Logo">'
    else:
        # Placeholder when no logo is present
        return '<div class="logo-placeholder">🎓</div>'


# ─────────────────────────────────────────────────────────────────────────────
# Header Component
# ─────────────────────────────────────────────────────────────────────────────

def render_header():
    logo_html = get_logo_html()
    st.markdown(f"""
    <div class="header-container">
        <div class="logo-container">
            {logo_html}
        </div>
        <div class="header-text">
            <h1 class="header-title">FYP Insight System</h1>
            <p class="header-subtitle">Your AI-powered Final Year Project Assistant</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# Welcome Message
# ─────────────────────────────────────────────────────────────────────────────

def render_welcome():
    st.markdown("""
    <div class="welcome-container">
        <div class="welcome-icon">💬</div>
        <h2 class="welcome-title">Welcome to FYP Insight!</h2>
        <p class="welcome-text">
            I'm your academic support assistant, ready to help with Final Year Project 
            questions using our university's knowledge base.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# Message Display
# ─────────────────────────────────────────────────────────────────────────────

def render_message(role: str, content: str):
    """Render a chat message with proper styling."""
    if role == "user":
        avatar = "👤"
        bubble_class = "user"
    else:
        avatar = "🤖"
        bubble_class = "assistant"
    
    st.markdown(f"""
    <div class="message-row {bubble_class}">
        {"" if role == "user" else f'<div class="message-avatar {bubble_class}">{avatar}</div>'}
        <div class="message-bubble {bubble_class}">{content}</div>
        {f'<div class="message-avatar {bubble_class}">{avatar}</div>' if role == "user" else ""}
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────────────────────────────────────

def render_sidebar():
    with st.sidebar:
        st.markdown("### ⚙️ Settings")
        st.markdown("---")
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.session_state.chat_history = []
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📚 About")
        st.markdown("""
        <div class="info-box">
            <strong>FYP Insight System</strong> uses advanced AI to answer 
            your questions based on university FYP documents, proposals, 
            and guidelines.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 💡 Tips")
        st.markdown("""
        - Be specific in your questions
        - Ask about FYP proposals, guidelines, or reports
        - Reference specific documents if needed
        """)
        
        st.markdown("---")
        st.markdown(
            '<div class="footer">© 2026 FYP Insight System</div>',
            unsafe_allow_html=True
        )


# ─────────────────────────────────────────────────────────────────────────────
# Main Application
# ─────────────────────────────────────────────────────────────────────────────

def main():
    # Load custom CSS
    load_custom_css()
    
    # Initialize session state
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    # Render components
    render_header()
    render_sidebar()
    
    # Show welcome message if no chat history
    if not st.session_state.messages:
        render_welcome()
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask about your Final Year Project..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = answer_question(
                    question=prompt,
                    chat_history=st.session_state.chat_history
                )
            st.markdown(response)
        
        # Update session state
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.session_state.chat_history.append((prompt, response))


if __name__ == "__main__":
    main()
