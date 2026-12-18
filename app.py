import streamlit as st
from config.settings import settings
from services.gemini_service import GeminiService
from ui.styles import apply_futuristic_theme
from ui.components import render_hud_header, render_ai_core, render_sidebar

# 1. Page Config (Wide layout for futuristic command center feel)
st.set_page_config(
    page_title=f"{settings.APP_NAME} | Command HUD",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Inject Futuristic CSS Theme
apply_futuristic_theme()


# 3. Initialize AI Service
@st.cache_resource
def get_ai_service() -> GeminiService:
    return GeminiService()


try:
    ai_service = get_ai_service()
except ValueError as e:
    st.error(f"Configuration Error: {e}")
    st.stop()

# 4. Initialize Conversation Memory
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "APEX online. Tactical HUD initialized and all primary systems nominal. How may I assist you?",
        }
    ]

# 5. Render Sidebar Controls & Telemetry
render_sidebar(message_count=len(st.session_state.messages))

# 6. Render Main HUD Header
render_hud_header()

# 7. Split Dashboard: Left/Top Core Visualizer & Right/Bottom Comms Feed
col_core, col_chat = st.columns([1, 2.3], gap="large")

with col_core:
    core_placeholder = st.empty()
    with core_placeholder.container():
        render_ai_core(is_processing=False)

    st.html("""
        <div class="telemetry-card" style="margin-top: 12px; text-align: center;">
            <div class="telemetry-label">Subsystems Status</div>
            <div class="telemetry-value" style="font-size: 0.8rem; color: #7FA8C9;">
                CHAT: ONLINE &nbsp;|&nbsp; VOICE: PHASE 3 &nbsp;|&nbsp; AUTO: PHASE 4
            </div>
        </div>
        """)

with col_chat:
    # Render conversation history
    for message in st.session_state.messages:
        avatar = "💠" if message["role"] == "assistant" else "👤"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

# 8. Command Input Bar (Pinned to bottom)
if user_prompt := st.chat_input("Transmit directive to APEX..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with col_chat:
        with st.chat_message("user", avatar="👤"):
            st.markdown(user_prompt)

    # Switch AI Core to high-speed 'processing' animation while Gemini thinks
    with core_placeholder.container():
        render_ai_core(is_processing=True)

    # Generate response
    with col_chat:
        with st.chat_message("assistant", avatar="💠"):
            with st.spinner("Synthesizing neural response..."):
                ai_reply = ai_service.generate_response(st.session_state.messages)
                st.markdown(ai_reply)

    # Save response and rerun to restore standby core state & update telemetry count
    st.session_state.messages.append({"role": "assistant", "content": ai_reply})
    st.rerun()
