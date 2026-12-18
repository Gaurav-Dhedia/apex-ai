import streamlit as st


def apply_futuristic_theme() -> None:
    """Injects custom JARVIS-inspired CSS and keyframe animations into Streamlit."""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Rajdhani:wght@400;500;600;700&display=swap');

    /* Global Background & Typography */
    .stApp {
        background: radial-gradient(circle at 50% 15%, #0D1B33 0%, #050A14 65%, #02050A 100%);
        font-family: 'Rajdhani', sans-serif;
        color: #E2F1FF;
    }

    h1, h2, h3, .apex-title {
        font-family: 'Orbitron', sans-serif !important;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    /* Hide default Streamlit top header bar decoration */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Sidebar Aerospace Panel */
    section[data-testid="stSidebar"] {
        background-color: rgba(8, 15, 29, 0.92) !important;
        border-right: 1px solid rgba(0, 240, 255, 0.25);
        box-shadow: 4px 0 20px rgba(0, 240, 255, 0.05);
    }

    /* Futuristic HUD Banner */
    .hud-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 12px 20px;
        background: rgba(11, 19, 36, 0.75);
        border: 1px solid rgba(0, 240, 255, 0.35);
        border-left: 4px solid #00F0FF;
        border-radius: 6px;
        box-shadow: 0 0 18px rgba(0, 240, 255, 0.12);
        margin-bottom: 16px;
    }

    .hud-brand {
        font-family: 'Orbitron', sans-serif;
        font-size: 1.5rem;
        font-weight: 800;
        color: #00F0FF;
        text-shadow: 0 0 12px rgba(0, 240, 255, 0.6);
        margin: 0;
    }

    .hud-subtitle {
        font-size: 0.85rem;
        color: #7FA8C9;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin: 0;
    }

    .hud-status-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 6px 14px;
        background: rgba(0, 240, 255, 0.08);
        border: 1px solid rgba(0, 240, 255, 0.4);
        border-radius: 20px;
        font-family: 'Orbitron', sans-serif;
        font-size: 0.75rem;
        color: #00F0FF;
    }

    .status-dot {
        width: 8px;
        height: 8px;
        background-color: #00FF9D;
        border-radius: 50%;
        box-shadow: 0 0 8px #00FF9D;
        animation: blink 2s infinite;
    }

    /* Central Circular Animated AI Core */
    .core-wrapper {
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        width: 100% !important;
        padding: 18px 0 10px 0;
    }

    .ai-core {
        position: relative;
        width: 130px;
        height: 130px;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .core-ring-outer {
        position: absolute;
        width: 130px;
        height: 130px;
        border-radius: 50%;
        border: 2px dashed rgba(0, 240, 255, 0.55);
        box-shadow: 0 0 20px rgba(0, 240, 255, 0.2);
        animation: spin-cw 14s linear infinite;
    }

    .core-ring-middle {
        position: absolute;
        width: 98px;
        height: 98px;
        border-radius: 50%;
        border: 3px solid transparent;
        border-top: 3px solid #00F0FF;
        border-bottom: 3px solid #0077FF;
        animation: spin-ccw 6s linear infinite;
    }

    .core-nucleus {
        width: 56px;
        height: 56px;
        border-radius: 50%;
        background: radial-gradient(circle, #FFFFFF 0%, #00F0FF 45%, #0051FF 100%);
        box-shadow: 0 0 25px #00F0FF, 0 0 45px rgba(0, 119, 255, 0.7);
        animation: core-pulse 3s ease-in-out infinite;
    }

    /* Active Processing State (Faster Spin & Brighter Glow) */
    .ai-core.processing .core-ring-outer {
        animation: spin-cw 3s linear infinite;
        border-color: #00FF9D;
    }
    .ai-core.processing .core-ring-middle {
        animation: spin-ccw 1.5s linear infinite;
        border-top-color: #00FF9D;
    }
    .ai-core.processing .core-nucleus {
        animation: core-pulse 0.8s ease-in-out infinite;
    }

    .core-label {
        margin-top: 16px;
        font-family: 'Orbitron', sans-serif;
        font-size: 0.72rem;
        letter-spacing: 2px;
        color: #7FA8C9;
        text-align: center;
        width: 100%;
    }

    /* Telemetry Cards */
    .telemetry-card {
        background: rgba(11, 19, 36, 0.65);
        border: 1px solid rgba(0, 240, 255, 0.22);
        border-radius: 6px;
        padding: 10px 14px;
        margin-bottom: 10px;
    }

    .telemetry-label {
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        color: #7FA8C9;
    }

    .telemetry-value {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.95rem;
        color: #00F0FF;
        margin-top: 2px;
    }

    /* Chat Message Containers */
    div[data-testid="stChatMessage"] {
        background: rgba(11, 19, 36, 0.72);
        border: 1px solid rgba(0, 240, 255, 0.2);
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 10px;
        transition: border-color 0.25s ease;
    }

    div[data-testid="stChatMessage"]:hover {
        border-color: rgba(0, 240, 255, 0.5);
    }

    /* Buttons */
    .stButton > button {
        background: rgba(0, 240, 255, 0.08) !important;
        color: #00F0FF !important;
        border: 1px solid rgba(0, 240, 255, 0.45) !important;
        border-radius: 5px !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 0.78rem !important;
        letter-spacing: 1px;
        transition: all 0.25s ease !important;
    }

    .stButton > button:hover {
        background: rgba(0, 240, 255, 0.22) !important;
        box-shadow: 0 0 14px rgba(0, 240, 255, 0.45) !important;
        border-color: #00F0FF !important;
    }

    /* Keyframe Animations */
    @keyframes spin-cw {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    @keyframes spin-ccw {
        0% { transform: rotate(360deg); }
        100% { transform: rotate(0deg); }
    }
    @keyframes core-pulse {
        0%, 100% { transform: scale(0.95); opacity: 0.88; }
        50% { transform: scale(1.06); opacity: 1; }
    }
    @keyframes blink {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.35; }
    }
    </style>
    """
    st.html(css)
