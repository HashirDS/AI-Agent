import streamlit as st
from main import run_agent

# ---- Page Config ----
st.set_page_config(
    page_title="Personal AI Assistant",
    page_icon="🧠",
    layout="centered"
)

# ---- Sidebar ----
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712100.png", width=120)
    st.markdown("## 🧠 AI Assistant")
    st.markdown("Your personal AI helper for **Weather**, **News**, **Crypto Prices**, and more!")
    st.markdown("---")
    st.markdown("**Developer:** Hashir Data Scientist")
    st.markdown("📧 Contact: [asher.mehfooz@gmail.com](mailto:asher.mehfooz@gmail.com)")
    if st.button("Delete Chat History"):
        st.session_state.messages = []
        st.experimental_rerun()

# ---- Title ----
st.markdown("<h1 style='text-align: center;'> AI Assistant</h1>", unsafe_allow_html=True)
st.caption("Developed by Hashir ")

# ---- Initialize Session State ----
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---- Display Chat History ----
for message in st.session_state.messages:
    role_icon = "👤" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=role_icon):
        st.markdown(message["content"])

# ---- Chat Input ----
if prompt := st.chat_input("Ask me anything... 🌍"):
    # Save & display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Get agent response
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."):
            response = run_agent(prompt)
            st.markdown(response)

    # Save assistant message
    st.session_state.messages.append({"role": "assistant", "content": response})
