import streamlit as st
from chatbot import handle_conversation

# Initialize session state variables
if "messages" not in st.session_state:
    st.session_state.messages = []
if "step" not in st.session_state:
    st.session_state.step = "greeting"
if "candidate_data" not in st.session_state:
    st.session_state.candidate_data = {}
if "end_convo" not in st.session_state:
    st.session_state.end_convo = False

st.set_page_config(page_title="TalentScout Assistant", page_icon="🤖")
st.title("🤖 TalentScout Hiring Assistant")
st.markdown("Welcome! I’m your AI assistant to help with initial screening. Let's begin! 😊")

# Display chat history with emojis
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "user":
            st.markdown(f"**{msg['content']}**")
        else:
            st.markdown(f"{msg['content']}")

# Chat input with emoji-enhanced button
if not st.session_state.end_convo:
    user_input = st.chat_input("👋 Say something...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(f"**{user_input}**")

        with st.chat_message("assistant"):
            response = handle_conversation(user_input)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})

else:
    st.success("Conversation ended. Thank you for applying! ✅")
    st.button("Give Feedback 📝", on_click=lambda: st.session_state.step == "feedback")

