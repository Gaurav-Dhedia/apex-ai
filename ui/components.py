import streamlit as st
from config.settings import settings


def render_hud_header(
    voice_enabled: bool,
    automation_enabled: bool,
    web_enabled: bool,
    is_processing: bool = False,
) -> None:
    """Renders a compact header with a mini animated AI core and honest status pills."""
    core_class = "core-mini processing" if is_processing else "core-mini"
    subtitle = "Thinking..." if is_processing else settings.APP_SUBTITLE

    voice_cls = "status-pill on" if voice_enabled else "status-pill"
    auto_cls = "status-pill on" if automation_enabled else "status-pill"
    web_cls = "status-pill on" if web_enabled else "status-pill"

    st.html(f"""
        <div class="hud-header">
            <div class="hud-brand-group">
                <div class="{core_class}">
                    <div class="core-mini-dot"></div>
                </div>
                <div>
                    <div class="hud-brand">{settings.APP_NAME}</div>
                    <div class="hud-subtitle">{subtitle}</div>
                </div>
            </div>
            <div class="hud-status-pills">
                <span class="{voice_cls}">Voice: {"On" if voice_enabled else "Off"}</span>
                <span class="{auto_cls}">Actions: {"On" if automation_enabled else "Off"}</span>
                <span class="{web_cls}">Web: {"On" if web_enabled else "Off"}</span>
            </div>
        </div>
        """)


def render_sidebar(
    message_count: int, memory_service
) -> tuple[bool, bool, bool, str]:
    """Renders a simplified sidebar: mode, toggles, memories, and an About expander."""
    with st.sidebar:
        st.markdown("### Mode")
        assistant_mode = st.selectbox(
            "Assistant mode",
            ["General", "Coding Assistant", "Research & Analysis"],
            label_visibility="collapsed",
        )

        st.divider()
        st.markdown("### Features")
        voice_enabled = st.toggle("Voice replies (TTS)", value=True)
        automation_enabled = st.toggle("Desktop actions", value=True)
        web_enabled = st.toggle("Live web search", value=True)

        st.divider()
        st.markdown("### Memories")
        with st.form("add_memory_form", clear_on_submit=True):
            new_fact = st.text_input(
                "Add a fact or preference",
                placeholder="e.g., I use Python 3.14 on Windows 11",
                label_visibility="collapsed",
            )
            if st.form_submit_button("Save memory", use_container_width=True):
                if memory_service.add_memory(new_fact):
                    st.success("Saved.")
                    st.rerun()
                else:
                    st.warning("Empty or duplicate memory.")

        saved_memories = memory_service.get_memories()
        if saved_memories:
            for mem in saved_memories:
                col_m, col_del = st.columns([5, 1])
                col_m.caption(f"• {mem['fact']}")
                if col_del.button("✕", key=f"del_mem_{mem['id']}", help="Delete memory"):
                    memory_service.delete_memory(mem["id"])
                    st.rerun()
        else:
            st.caption("No saved memories yet.")

        st.divider()
        if st.session_state.get("confirm_clear_chat"):
            st.warning("Delete all chat messages? Your saved memories will stay.")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Yes, clear", use_container_width=True, type="primary"):
                    memory_service.clear_messages()
                    st.session_state.messages = []
                    st.session_state.pop("last_audio_bytes", None)
                    st.session_state.pop("last_voice_hash", None)
                    st.session_state.pop("pending_action", None)
                    st.session_state.confirm_clear_chat = False
                    st.rerun()
            with c2:
                if st.button("Cancel", use_container_width=True):
                    st.session_state.confirm_clear_chat = False
                    st.rerun()
        else:
            if st.button("Clear chat history", use_container_width=True):
                st.session_state.confirm_clear_chat = True
                st.rerun()

        with st.expander("About"):
            st.caption(f"**Model:** `{settings.DEFAULT_MODEL}`")
            st.caption(f"**Voice:** `{settings.DEFAULT_VOICE}`")
            st.caption(f"**Messages in history:** {message_count}")

    return voice_enabled, automation_enabled, web_enabled, assistant_mode