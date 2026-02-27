import streamlit as st
import time
from main import process_query
import pandas as pd

# -------------------------
# Page configuration
# -------------------------
st.set_page_config(page_title="Health Assistant", page_icon="💊", layout="wide")

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("🩺 Safe Health Chatbot")
st.sidebar.markdown(
    """
    <div style="background-color:#E8F5BD;padding:10px;border-radius:10px;">
    **Instructions:**
    - Ask general health questions.
    - This chatbot provides educational info **only**.
    - It does **not diagnose** or prescribe.
    - For emergencies, seek professional help.
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------------
# Session state
# -------------------------
if "conversation" not in st.session_state:
    st.session_state.conversation = []

if st.sidebar.button("Clear Chat"):
    st.session_state.conversation = []

# Download chat as CSV
def download_chat():
    if st.session_state.conversation:
        df = pd.DataFrame([
            {"User": msg["user"], "Bot": msg["bot"]}
            for msg in st.session_state.conversation
        ])
        return df.to_csv(index=False).encode("utf-8")
    return None

csv = download_chat()
if csv:
    st.sidebar.download_button(
        "💾 Download Chat",
        data=csv,
        file_name="chat_history.csv",
        mime="text/csv"
    )

# -------------------------
# Callback to send message
# -------------------------
def send_message():
    user_input = st.session_state.user_input
    if user_input.strip() != "":
        placeholder = st.empty()
        with placeholder.container():
            st.markdown("<b>Bot is typing...</b>", unsafe_allow_html=True)
            time.sleep(1.2)

        response = process_query(user_input, st.session_state.conversation)
        st.session_state.conversation.append({"user": user_input, "bot": response})
        st.session_state.user_input = ""

# -------------------------
# User input box
# -------------------------
st.text_input(
    "Type your question here:",
    key="user_input",
    on_change=send_message
)

# -------------------------
# Display conversation (latest first)
# -------------------------
for chat in reversed(st.session_state.conversation):
    # User bubble
    user_bubble = f"""
    <div style="
        background-color:#C7EABB;
        padding:10px;
        border-radius:10px;
        margin-bottom:5px;
        max-width:70%;
    ">
        <b>You:</b> {chat['user']}
    </div>
    """

    # Bot bubble
    bot_bg = "#84B179" if "emergency" in chat['bot'].lower() else "#A2CB8B"
    bot_bubble = f"""
    <div style="
        background-color:{bot_bg};
        padding:10px;
        border-radius:10px;
        margin-bottom:10px;
        max-width:70%;
    ">
        <b>Bot:</b> {chat['bot']}
    </div>
    """

    st.markdown(user_bubble, unsafe_allow_html=True)
    st.markdown(bot_bubble, unsafe_allow_html=True)

# -------------------------
# Footer
# -------------------------
st.markdown(
    "<hr><p style='text-align:center;color:gray;'>Powered by Mistral Local LLM + Safety Guardrails</p>",
    unsafe_allow_html=True
)