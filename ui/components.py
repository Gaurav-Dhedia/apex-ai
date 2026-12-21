import streamlit as st
from config.settings import settings


def render_hud_header() -> None:
    """Renders the top aerospace command banner."""
    st.html(f"""
        <div class="hud-header">
            <div>
                <div class="hud-brand">💠 {settings.APP_NAME}</div>
                <div class="hud-subtitle">{settings.APP_SUBTITLE}</div>
            </div>
            <div class="hud-status-badge">
                <span class="status-dot"></span>
                NEURAL CORE ONLINE
            </div>
        </div>
        """)


def render_ai_core(is_processing: bool = False) -> None:
    """Renders the central circular animated AI core."""
    state_class = "processing" if is_processing else ""
    status_text = (
        "SYNTHESIZING RESPONSE..."
        if is_processing
        else "CORE STANDBY // AWAITING DIRECTIVE"
    )
    st.html(f"""
        <div class="core-wrapper">
            <div class="ai-core {state_class}">
                <div class="core-ring-outer"></div>
                <div class="core-ring-middle"></div>
                <div class="core-nucleus"></div>
            </div>
            <div class="core-label">{status_text}</div>
        </div>
        """)


def render_sidebar(message_count: int) -> tuple[bool, bool]:
    """
    Renders the left tactical control and telemetry panel.
    Returns (voice_enabled, automation_enabled).
    """
    with st.sidebar:
        st.markdown("### ⚙️ SYSTEM TELEMETRY")

        st.html(f"""
            <div class="telemetry-card">
                <div class="telemetry-label">Active Neural Engine</div>
                <div class="telemetry-value">{settings.DEFAULT_MODEL}</div>
            </div>
            <div class="telemetry-card">
                <div class="telemetry-label">Context Buffer</div>
                <div class="telemetry-value">{message_count} Messages</div>
            </div>
            <div class="telemetry-card">
                <div class="telemetry-label">Security Protocol</div>
                <div class="telemetry-value" style="color:#00FF9D;">ENV SHIELD ACTIVE</div>
            </div>
            """)

        st.divider()
        st.markdown("### 🎙️ VOICE MODULE")
        voice_enabled = st.toggle("Enable Voice Replies (TTS)", value=True)
        st.caption(f"Voice Profile: `{settings.DEFAULT_VOICE}`")

        st.divider()
        st.markdown("### 🖥️ AUTOMATION MODULE")
        automation_enabled = st.toggle("Enable Desktop Automation", value=True)
        st.caption("Requires manual configuration before executing.")
        
        st.divider()
        st.markdown("### 🌐 INTERNET INTELLIGENCE")
        web_enabled = st.toggle("Enable Live Web Search", value=True)
        st.caption("Triggers on `search: ...` or pasted URLs.")
        
        st.divider()
        st.markdown("### 🛠️ MEMORY CONTROLS")
        if st.button("🗑️ PURGE MEMORY BUFFER", use_container_width=True):
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": "Memory buffer purged. Neural registers clean and ready for new directives.",
                }
            ]
            st.session_state.pop("last_audio_bytes", None)
            st.session_state.pop("last_voice_hash", None)
            st.session_state.pop("pending_action", None)
            st.rerun()

    return voice_enabled, automation_enabled, web_enabled
