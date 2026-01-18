import streamlit as st
import requests
import json

# 1. Setup the Web Page Interface
st.set_page_config(page_title="KTU Student AI", page_icon="🎓")
st.title("🤖 KTU-GPT: Your Engineering Mate")
st.markdown("Focused on KTU Syllabus & Local Context")

# 2. The Secret Sauce (Prompt Engineering)
# This tells the AI to act like a Kerala Engineering Tutor
SYSTEM_PROMPT = "You are a helpful tutor for BTech students under KTU (Kerala Technological University). Use simple English and occasionally Malayalam terms (like 'Manasilayo?' or 'Chetta') to be friendly. Focus on exam-oriented points."

# 3. Sidebar for API Key (Keep it safe!)
api_key = st.sidebar.text_input("Enter OpenRouter API Key", type="password")

# 4. Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about any KTU subject..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 5. Call the AI Brain (OpenRouter)
    if api_key:
        response = requests.post(
          url="https://openrouter.ai/api/v1/chat/completions",
          headers={"Authorization": f"Bearer {api_key}"},
          data=json.dumps({
            "model": "google/gemini-2.0-flash-exp:free", # Using a FREE model!
            "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages
          })
        )
        answer = response.json()['choices'][0]['message']['content']
        
        with st.chat_message("assistant"):
            st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
    else:
        st.error("Please enter your API Key in the sidebar to start!")