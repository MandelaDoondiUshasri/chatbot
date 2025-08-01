from dotenv import load_dotenv
import streamlit as st
import os
import google.generativeai as genai

# Load environment variables

dotenv_path = os.path.join(os.path.dirname(__file__), 'usha.env')
load_dotenv(dotenv_path)


# Configure Google Gemini API
genai.configure(api_key=os.getenv("AIzaSyCsmMAVea9eZs6RTv0b6YUejw9fuKPuJmA"))

# Initialize the Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")
chat = model.start_chat(history=[])

def get_gemini_response(question):
    response = chat.send_message(question, stream=True)
    return response

# Streamlit App Configuration
st.set_page_config(page_title="Q&A Chatbot", page_icon="🤖")

# Customizing Sidebar
with st.sidebar:
    st.title("🤖 Usha LLM Chatbot")
    st.markdown("Ask me anything using Gemini 1.5 Flash!")
    st.divider()
    st.markdown("📜 **Instructions:**")
    st.markdown("""
    - Type your question in the input box.
    - Click **'Ask the question'** to get a response.
    - Check the **Chat History** below for past interactions.
    """)

# Main Content
st.header("🗨️ Ask Your Question")

# Maintain chat history
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

# Input field for user question
input_text = st.text_input("Your question here", key="input")
submit = st.button("Ask the question")

if submit and input_text.strip():
    response = get_gemini_response(input_text)
    
    # Store user input in history
    st.session_state["chat_history"].append(("You", input_text))
    
    # Display response
    st.subheader("💬 Your Response:")
    full_response = ""
    for chunk in response:
        st.write(chunk.text)
        full_response += chunk.text + " "
    
    # Store bot response in history
    st.session_state["chat_history"].append(("Bot", full_response.strip()))

# Display chat history
if st.session_state["chat_history"]:
    st.subheader("📜 Chat History:")
    for role, text in st.session_state["chat_history"]:
        st.markdown(f"**{role}:** {text}")

# Footer
st.markdown("---")
st.markdown("💡 Powered by **Google Gemini API**")

