"""
FYP Insight System - CSS Styles
Centralized styling for the Streamlit chatbot UI.
"""

CUSTOM_CSS = """
<style>
/* ===== ROOT VARIABLES ===== */
:root {
    --primary-color: #1e3a5f;
    --primary-light: #2d5a8b;
    --secondary-color: #f0f4f8;
    --accent-color: #3498db;
    --text-dark: #1a1a2e;
    --text-light: #6c757d;
    --white: #ffffff;
    --shadow-sm: 0 2px 4px rgba(0,0,0,0.08);
    --shadow-md: 0 4px 12px rgba(0,0,0,0.12);
    --shadow-lg: 0 8px 24px rgba(0,0,0,0.16);
    --border-radius: 12px;
    --transition: all 0.3s ease;
}

/* ===== GLOBAL STYLES ===== */
.stApp {
    background: linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%);
}

/* Hide Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* ===== HEADER SECTION ===== */
.header-container {
    background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-light) 100%);
    padding: 1.5rem 2rem;
    border-radius: var(--border-radius);
    margin-bottom: 1.5rem;
    box-shadow: var(--shadow-md);
    display: flex;
    align-items: center;
    gap: 1.25rem;
}

.logo-container {
    flex-shrink: 0;
}

.logo-img {
    width: 70px;
    height: 70px;
    border-radius: 10px;
    background: var(--white);
    padding: 6px;
    box-shadow: var(--shadow-sm);
    object-fit: contain;
}

.logo-placeholder {
    width: 70px;
    height: 70px;
    border-radius: 10px;
    background: var(--white);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    box-shadow: var(--shadow-sm);
}

.header-text {
    flex-grow: 1;
}

.header-title {
    color: var(--white);
    font-size: 1.75rem;
    font-weight: 700;
    margin: 0 0 0.25rem 0;
    letter-spacing: -0.5px;
}

.header-subtitle {
    color: rgba(255, 255, 255, 0.85);
    font-size: 0.95rem;
    margin: 0;
    font-weight: 400;
}

/* ===== CHAT CONTAINER ===== */
.chat-container {
    background: var(--white);
    border-radius: var(--border-radius);
    box-shadow: var(--shadow-md);
    padding: 1rem;
    margin-bottom: 1rem;
    max-height: 500px;
    overflow-y: auto;
}

/* ===== MESSAGE BUBBLES ===== */
.message-row {
    display: flex;
    margin-bottom: 1rem;
    animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

.message-row.user {
    justify-content: flex-end;
}

.message-row.assistant {
    justify-content: flex-start;
}

.message-bubble {
    max-width: 80%;
    padding: 0.875rem 1.125rem;
    border-radius: 18px;
    font-size: 0.95rem;
    line-height: 1.5;
    box-shadow: var(--shadow-sm);
}

.message-bubble.user {
    background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-light) 100%);
    color: var(--white);
    border-bottom-right-radius: 4px;
}

.message-bubble.assistant {
    background: var(--secondary-color);
    color: var(--text-dark);
    border-bottom-left-radius: 4px;
}

.message-avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
    margin: 0 0.5rem;
}

.message-avatar.user {
    background: var(--primary-light);
    color: var(--white);
    order: 1;
}

.message-avatar.assistant {
    background: var(--accent-color);
    color: var(--white);
}

/* ===== INPUT AREA ===== */
.stChatInput {
    border-radius: var(--border-radius) !important;
}

.stChatInput > div {
    border-radius: var(--border-radius) !important;
    border: 2px solid #e0e0e0 !important;
    background: var(--white) !important;
    box-shadow: var(--shadow-sm) !important;
    transition: var(--transition) !important;
}

.stChatInput > div:focus-within {
    border-color: var(--accent-color) !important;
    box-shadow: 0 0 0 3px rgba(52, 152, 219, 0.15) !important;
}

.stChatInput textarea {
    font-size: 0.95rem !important;
}

/* ===== SIDEBAR ===== */
.css-1d391kg, [data-testid="stSidebar"] {
    background: var(--white);
}

/* ===== BUTTONS ===== */
.stButton > button {
    background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-light) 100%);
    color: var(--white);
    border: none;
    border-radius: 8px;
    padding: 0.5rem 1.25rem;
    font-weight: 500;
    transition: var(--transition);
    box-shadow: var(--shadow-sm);
}

.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: var(--shadow-md);
}

/* ===== INFO BOX ===== */
.info-box {
    background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
    border-left: 4px solid var(--accent-color);
    border-radius: 0 var(--border-radius) var(--border-radius) 0;
    padding: 1rem 1.25rem;
    margin-bottom: 1rem;
    font-size: 0.9rem;
    color: var(--text-dark);
}

.info-box strong {
    color: var(--primary-color);
}

/* ===== WELCOME MESSAGE ===== */
.welcome-container {
    text-align: center;
    padding: 2rem;
    background: var(--white);
    border-radius: var(--border-radius);
    box-shadow: var(--shadow-sm);
    margin-bottom: 1rem;
}

.welcome-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
}

.welcome-title {
    font-size: 1.25rem;
    color: var(--text-dark);
    margin-bottom: 0.5rem;
    font-weight: 600;
}

.welcome-text {
    color: var(--text-light);
    font-size: 0.95rem;
    max-width: 400px;
    margin: 0 auto;
}

/* ===== QUICK ACTIONS ===== */
.quick-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    justify-content: center;
    margin-top: 1rem;
}

.quick-action-btn {
    background: var(--secondary-color);
    border: 1px solid #dee2e6;
    border-radius: 20px;
    padding: 0.5rem 1rem;
    font-size: 0.85rem;
    color: var(--text-dark);
    cursor: pointer;
    transition: var(--transition);
}

.quick-action-btn:hover {
    background: var(--primary-color);
    color: var(--white);
    border-color: var(--primary-color);
}

/* ===== FOOTER ===== */
.footer {
    text-align: center;
    padding: 1rem;
    color: var(--text-light);
    font-size: 0.8rem;
    margin-top: 1rem;
}

/* ===== SCROLLBAR ===== */
::-webkit-scrollbar {
    width: 6px;
    height: 6px;
}

::-webkit-scrollbar-track {
    background: #f1f1f1;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb {
    background: #c1c1c1;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #a8a8a8;
}

/* ===== RESPONSIVE ===== */
@media (max-width: 768px) {
    .header-container {
        padding: 1rem 1.25rem;
    }
    
    .header-title {
        font-size: 1.35rem;
    }
    
    .logo-img, .logo-placeholder {
        width: 55px;
        height: 55px;
    }
    
    .message-bubble {
        max-width: 90%;
    }
}
</style>
"""
