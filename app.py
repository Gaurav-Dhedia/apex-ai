import streamlit as st
from config.settings import settings
from services.gemini_service import GeminiService

# 1. Configure Page Metadata
st.set_page_config(
    page_title=f"{settings.APP_NAME} | Core Interface",
    page_icon="💠",
    layout="centered",
)

# 2. Header Display
st.title(f"💠 {settings.APP_NAME}")
st.caption(settings.APP_SUBTITLE)
st.divider()


# 3. Initialize AI Service safely
@st.cache_resource
def get_ai_service() -> GeminiService:
    return GeminiService()


try:
    ai_service = get_ai_service()
except ValueError as e:
    st.error(f"Configuration Error: {e}")
    st.stop()

# 4. Initialize Conversation Memory in Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "APEX online. All primary systems nominal. How may I assist you today?",
        }
    ]

# 5. Sidebar Controls
with st.sidebar:
    st.header("System Controls")
    st.markdown(f"**Active Model:** `{settings.DEFAULT_MODEL}`")
    if st.button("Clear Conversation Memory", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Memory buffer cleared. Ready for new instructions."
            }
        ]
        st.rerun()

# 6. Render Existing Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
# 7. Handle New User Input
if user_prompt := st.chat_input("Enter command or query..."):
    # Append and display user message
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)
        
    # Generate and display AI response
    with st.chat_message("assistant"):
        with st.spinner("Processing..."):
            ai_reply = ai_service.generate_response(st.session_state.messages)
            st.markdown(ai_reply)
            
    # Save AI response to conversation context
    st.session_state.messages.append({"role": "assistant", "content": ai_reply})