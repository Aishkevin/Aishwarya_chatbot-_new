import streamlit as st
import google.generativeai as genai

# ---------------------------
# CONFIG
# ---------------------------

genai.configure(api_key=st.secrets["GROQ_API_KEY"])  # or put your key here temporarily

model = genai.GenerativeModel("gemini-pro")

# ---------------------------
# LOAD PERSONALITY FILE (Me.txt)
# ---------------------------

def load_personality():
    with open("Me.txt", "r", encoding="utf-8") as f:
        return f.read()

personality = load_personality()

# ---------------------------
# STREAMLIT UI
# ---------------------------

st.set_page_config(page_title="My AI Friend 💖", page_icon="🤖")
st.title("💬 Chat with Your AI Friend")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type something...")

if user_input:

    # Show user message
    st.chat_message("user").markdown(user_input)

    # Add to history
    st.session_state.messages.append({"role": "user", "content": user_input})

    try:
        # Combine personality + user input
        full_prompt = f"""
        {personality}

        USER MESSAGE:
        {user_input}

        Respond as per the rules above.
        """

        response = model.generate_content(full_prompt)
        bot_reply = response.text

    except Exception as e:
        bot_reply = "Oops 😢 Something went wrong. Please try again."

    # Show bot reply
    with st.chat_message("assistant"):
        st.markdown(bot_reply)

    # Save to history
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})