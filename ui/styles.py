import streamlit as st


def apply_futuristic_theme() -> None:
    """Applies the dark navy/cyan theme with improved readability."""
    st.html("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;700&family=Inter:wght@400;500;600&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
            color: #E6F1FF;
        }

        .stApp {
            background: radial-gradient(circle at top center, #0B192C 0%, #050A14 70%);
        }

        /* Compact Header */
        .hud-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 12px 18px;
            margin-bottom: 14px;
            border: 1px solid rgba(0, 240, 255, 0.22);
            border-radius: 12px;
            background: rgba(8, 18, 34, 0.85);
            backdrop-filter: blur(8px);
        }

        .hud-brand-group {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .hud-brand {
            font-family: 'Orbitron', sans-serif;
            font-size: 1.25rem;
            font-weight: 700;
            letter-spacing: 2px;
            color: #00F0FF;
            line-height: 1.1;
        }

        .hud-subtitle {
            font-size: 0.78rem;
            color: #9BBAD6;
            margin-top: 2px;
        }

        .hud-status-pills {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
            justify-content: flex-end;
        }

        .status-pill {
            font-size: 0.75rem;
            font-weight: 500;
            padding: 4px 10px;
            border-radius: 999px;
            border: 1px solid rgba(155, 186, 214, 0.3);
            color: #9BBAD6;
            background: rgba(15, 30, 52, 0.6);
        }

        .status-pill.on {
            border-color: rgba(0, 255, 157, 0.45);
            color: #00FF9D;
            background: rgba(0, 255, 157, 0.08);
        }

        /* Compact Animated AI Core in Header */
        .core-mini {
            position: relative;
            width: 34px;
            height: 34px;
            border-radius: 50%;
            border: 2px solid rgba(0, 240, 255, 0.35);
            border-top-color: #00F0FF;
            display: flex;
            align-items: center;
            justify-content: center;
            animation: spinSlow 6s linear infinite;
            flex-shrink: 0;
        }

        .core-mini.processing {
            border-top-color: #00FF9D;
            border-right-color: #00F0FF;
            animation: spinFast 0.9s linear infinite;
            box-shadow: 0 0 12px rgba(0, 240, 255, 0.6);
        }

        .core-mini-dot {
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: #00F0FF;
            box-shadow: 0 0 8px #00F0FF;
        }

        @keyframes spinSlow {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }

        @keyframes spinFast {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }

        /* Readable Sidebar Labels */
        section[data-testid="stSidebar"] {
            background-color: #070F1E;
            border-right: 1px solid rgba(0, 240, 255, 0.16);
        }

        .stCaption, [data-testid="stCaptionContainer"] {
            color: #A7C2DC !important;
            font-size: 0.82rem !important;
        }

        /* Chat Message Styling */
        [data-testid="stChatMessage"] {
            background: rgba(11, 25, 44, 0.55);
            border: 1px solid rgba(0, 240, 255, 0.12);
            border-radius: 10px;
            padding: 12px 16px;
        }
        </style>
        """)