import streamlit as st
import re
from config.settings import settings
from services.gemini_service import GeminiService
from services.voice_service import VoiceService
from services.automation_service import AutomationService
from services.web_service import WebService
from services.memory_service import MemoryService
from services.file_service import FileService
from ui.styles import apply_futuristic_theme
from ui.components import render_hud_header, render_ai_core, render_sidebar
from utils.logger import get_logger

# Initialize Logger
logger = get_logger("APEX.HUD")

# 1. Page Config
st.set_page_config(
    page_title=f"{settings.APP_NAME} | Command HUD",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Inject Futuristic CSS Theme
apply_futuristic_theme()


# 3. Initialize Services
@st.cache_resource
def get_services() -> (
    tuple[
        GeminiService,
        VoiceService,
        AutomationService,
        WebService,
        MemoryService,
        FileService,
    ]
):
    return (
        GeminiService(),
        VoiceService(),
        AutomationService(),
        WebService(),
        MemoryService(),
        FileService(),
    )


try:
    (
        ai_service,
        voice_service,
        automation_service,
        web_service,
        memory_service,
        file_service,
    ) = get_services()
except ValueError as e:
    logger.error(f"Configuration Error: {e}")
    st.error(f"Configuration Error: {e}")
    st.stop()

# 4. Initialize Session State from SQLite
if "messages" not in st.session_state:
    saved_messages = memory_service.load_messages()
    if saved_messages:
        st.session_state.messages = saved_messages
    else:
        welcome = "APEX online. Voice, HUD, automation, web, memory, and multimodal intelligence subsystems nominal. How may I assist you?"
        st.session_state.messages = [{"role": "assistant", "content": welcome}]
        memory_service.save_message("assistant", welcome)

# 5. Render Sidebar Controls & Telemetry
voice_enabled, automation_enabled, web_enabled, assistant_mode = render_sidebar(
    message_count=len(st.session_state.messages),
    memory_service=memory_service,
)

# 6. Render Main HUD Header
render_hud_header()

# 7. Split Dashboard Layout
col_core, col_chat = st.columns([1, 2.3], gap="large")

with col_core:
    core_placeholder = st.empty()
    with core_placeholder.container():
        render_ai_core(is_processing=False)

    st.html("""
        <div class="telemetry-card" style="margin-top: 12px; text-align: center;">
            <div class="telemetry-label">Subsystems Status</div>
            <div class="telemetry-value" style="font-size: 0.72rem; color: #7FA8C9;">
                CHAT: ON &nbsp;|&nbsp; VOICE: ON &nbsp;|&nbsp; AUTO: ON &nbsp;|&nbsp; WEB: ON &nbsp;|&nbsp; MEM: ON &nbsp;|&nbsp; AI+: ON
            </div>
        </div>
        """)

    # Voice Input Control (Browser Microphone)
    st.markdown("##### 🎙️ VOICE COMMAND INPUT")
    audio_input = st.audio_input("Record directive", label_visibility="collapsed")

    # Document & Image Input (Phase 7)
    st.markdown("##### 📎 DOCUMENT & IMAGE INPUT")
    uploaded_file = st.file_uploader(
        "Attach PDF, Image, or Code file",
        type=["pdf", "png", "jpg", "jpeg", "webp", "txt", "md", "py"],
        label_visibility="collapsed",
    )

    # Play latest TTS reply with built-in Pause/Stop control
    if voice_enabled and st.session_state.get("last_audio_bytes"):
        st.markdown("##### 🔊 APEX AUDIO OUTPUT")
        st.audio(st.session_state.last_audio_bytes, format="audio/mp3", autoplay=True)

with col_chat:
    # Pending Action Confirmation Banner (Human-in-the-loop safety check)
    if pending := st.session_state.get("pending_action"):
        st.warning(
            f"🛡️ **Permission Required:** APEX wants to execute **`{pending['action']}`** "
            f"on target **`{pending['target'] or 'APEX_Workspace'}`**."
        )
        col_yes, col_no = st.columns(2)
        with col_yes:
            if st.button("✅ Approve & Execute", use_container_width=True):
                result = automation_service.execute_action(
                    pending["action"], pending["target"]
                )
                logger.info(
                    f"Executed action: {pending['action']} -> {pending['target']}"
                )
                st.session_state.messages.append(
                    {"role": "assistant", "content": result}
                )
                memory_service.save_message("assistant", result)
                st.session_state.pop("pending_action", None)
                st.rerun()
        with col_no:
            if st.button("❌ Cancel Action", use_container_width=True):
                cancel_msg = "Action cancelled by user."
                logger.info(f"Cancelled action: {pending['action']} -> {pending['target']}")
                st.session_state.messages.append(
                    {"role": "assistant", "content": cancel_msg}
                )
                memory_service.save_message("assistant", cancel_msg)
                st.session_state.pop("pending_action", None)
                st.rerun()

    # Render conversation history
    for message in st.session_state.messages:
        avatar = "💠" if message["role"] == "assistant" else "👤"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])


# 8. Helper to process either typed or spoken prompts
def handle_prompt(prompt_text: str) -> None:
    st.session_state.messages.append({"role": "user", "content": prompt_text})
    memory_service.save_message("user", prompt_text)
    logger.info(f"User prompt processed ({assistant_mode} mode).")

    # Check for desktop automation intent before sending to general chat
    if automation_enabled:
        with core_placeholder.container():
            render_ai_core(is_processing=True)
        detected = ai_service.detect_action(prompt_text)
        if detected:
            st.session_state.pending_action = detected
            st.rerun()

    with col_chat:
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt_text)

    with core_placeholder.container():
        render_ai_core(is_processing=True)

    ai_reply = None

    # Check for live web search or URL summarization
    if web_enabled:
        url_match = re.search(r"https?://\S+", prompt_text)
        if url_match:
            target_url = url_match.group(0).rstrip(".,)")
            with st.spinner(f"Reading {target_url}..."):
                page_text = web_service.fetch_page_text(target_url)
            if page_text:
                ai_reply = ai_service.generate_web_grounded_response(
                    prompt_text,
                    page_text,
                    [{"title": target_url, "href": target_url}],
                )
        elif prompt_text.lower().startswith("search:"):
            query = prompt_text[7:].strip()
            with st.spinner(f"Searching the web for '{query}'..."):
                results = web_service.search_web(query)
            if results:
                context = web_service.format_results_for_prompt(results)
                ai_reply = ai_service.generate_web_grounded_response(
                    query, context, results
                )
            else:
                ai_reply = "⚠️ No live web results found. Please try a different query."

    # Check for attached PDF, document, or image (Phase 7)
    if ai_reply is None and uploaded_file is not None:
        memory_ctx = memory_service.format_memories_for_prompt()
        mime = uploaded_file.type or ""
        if mime.startswith("image/"):
            with st.spinner(f"Analyzing image `{uploaded_file.name}`..."):
                ai_reply = ai_service.analyze_multimodal(
                    user_prompt=prompt_text,
                    file_bytes=uploaded_file.getvalue(),
                    mime_type=mime,
                    mode=assistant_mode,
                    memory_context=memory_ctx,
                )
        else:
            with st.spinner(f"Reading document `{uploaded_file.name}`..."):
                doc_text = file_service.extract_text(uploaded_file)
            if doc_text:
                ai_reply = ai_service.analyze_multimodal(
                    user_prompt=prompt_text,
                    document_text=doc_text,
                    mode=assistant_mode,
                    memory_context=memory_ctx,
                )
            else:
                ai_reply = (
                    f"⚠️ Could not extract readable text from `{uploaded_file.name}`."
                )

    with col_chat:
        with st.chat_message("assistant", avatar="💠"):
            if ai_reply is None:
                with st.spinner("Synthesizing neural response..."):
                    memory_ctx = memory_service.format_memories_for_prompt()
                    ai_reply = ai_service.generate_response(
                        st.session_state.messages, memory_context=memory_ctx
                    )
            st.markdown(ai_reply)

    st.session_state.messages.append({"role": "assistant", "content": ai_reply})
    memory_service.save_message("assistant", ai_reply)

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
            transcript = ai_service.transcribe_audio(
                raw_audio, mime_type=audio_input.type or "audio/wav"
            )
        if transcript:
            handle_prompt(transcript)
        else:
            st.warning(
                "Could not transcribe audio. Please speak clearly and try again."
            )

# 10. Handle Typed Text Input
if user_prompt := st.chat_input("Transmit directive to APEX..."):
    handle_prompt(user_prompt)