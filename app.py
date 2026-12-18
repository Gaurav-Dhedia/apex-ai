import streamlit as st
from config.settings import settings
from services.gemini_service import GeminiService
from services.voice_service import VoiceService
from ui.styles import apply_futuristic_theme
from ui.components import render_hud_header, render_ai_core, render_sidebar

# 1. Page Config
st.set_page_config(
    page_title=f"{settings.APP_NAME} | Command HUD",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inject Futuristic CSS Theme
apply_futuristic_theme()

# 3. Initialize Services
@st.cache_resource
def get_services() -> tuple[GeminiService, VoiceService]:
    return GeminiService(), VoiceService()

try:
    ai_service, voice_service = get_services()
except ValueError as e:
    st.error(f"Configuration Error: {e}")
    st.stop()

# 4. Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "APEX online. Voice and tactical HUD subsystems nominal. How may I assist you?"
        }
    ]

# 5. Render Sidebar Controls & Telemetry
voice_enabled = render_sidebar(message_count=len(st.session_state.messages))

# 6. Render Main HUD Header
render_hud_header()

# 7. Split Dashboard Layout
col_core, col_chat = st.columns([1, 2.3], gap="large")

with col_core:
    core_placeholder = st.empty()
    with core_placeholder.container():
        render_ai_core(is_processing=False)

    st.html(
        """
        <div class="telemetry-card" style="margin-top: 12px; text-align: center;">
            <div class="telemetry-label">Subsystems Status</div>
            <div class="telemetry-value" style="font-size: 0.8rem; color: #7FA8C9;">
                CHAT: ONLINE &nbsp;|&nbsp; VOICE: ONLINE &nbsp;|&nbsp; AUTO: PHASE 4
            </div>
        </div>
        """
    )

    # Voice Input Control (Browser Microphone)
    st.markdown("##### 🎙️ VOICE COMMAND INPUT")
    audio_input = st.audio_input("Record directive", label_visibility="collapsed")

    # Play latest TTS reply with built-in Pause/Stop control
    if voice_enabled and st.session_state.get("last_audio_bytes"):
        st.markdown("##### 🔊 APEX AUDIO OUTPUT")
        st.audio(st.session_state.last_audio_bytes, format="audio/mp3", autoplay=True)

with col_chat:
    for message in st.session_state.messages:
        avatar = "💠" if message["role"] == "assistant" else "👤"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

# 8. Helper to process either typed or spoken prompts
def handle_prompt(prompt_text: str) -> None:
    st.session_state.messages.append({"role": "user", "content": prompt_text})
    with col_chat:
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt_text)

    with core_placeholder.container():
        render_ai_core(is_processing=True)

    with col_chat:
        with st.chat_message("assistant", avatar="💠"):
            with st.spinner("Synthesizing neural response..."):
                ai_reply = ai_service.generate_response(st.session_state.messages)
                st.markdown(ai_reply)

    st.session_state.messages.append({"role": "assistant", "content": ai_reply})

    if voice_enabled and not ai_reply.startswith("⚠️"):
        audio_bytes = voice_service.text_to_speech(ai_reply)
        if audio_bytes:
            st.session_state.last_audio_bytes = audio_bytes
    else:
        st.session_state.pop("last_audio_bytes", None)

    st.rerun()

# 9. Handle New Voice Recording (avoid re-processing the same clip on rerun)
if audio_input is not None:
    raw_audio = audio_input.getvalue()
    audio_hash = hash(raw_audio)
    if st.session_state.get("last_voice_hash") != audio_hash:
        st.session_state.last_voice_hash = audio_hash
        with core_placeholder.container():
            render_ai_core(is_processing=True)
        with st.spinner("Transcribing voice directive..."):
            transcript = ai_service.transcribe_audio(raw_audio, mime_type=audio_input.type or "audio/wav")
        if transcript:
            handle_prompt(transcript)
        else:
            st.warning("Could not transcribe audio. Please speak clearly and try again.")

# 10. Handle Typed Text Input
if user_prompt := st.chat_input("Transmit directive to APEX..."):
    handle_prompt(user_prompt)