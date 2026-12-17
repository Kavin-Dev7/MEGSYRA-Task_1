import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="MEG-CHAT",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 MEG-CHAT")
st.subheader("LLM-Powered AI Application")

st.write(
    "An AI assistant powered by Google Gemini "
    "using structured prompting."
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

prompt = st.text_area(
    "Enter your prompt",
    placeholder="Ask me anything..."
)

def create_structured_prompt(user_input):

    return f"""
ROLE:
You are MEG-CHAT, a helpful and knowledgeable AI assistant.

TASK:
Understand the user's request and provide an accurate,
relevant and useful response.

USER INPUT:
{user_input}

INSTRUCTIONS:
1. Answer the user's actual question.
2. Use simple and understandable language.
3. Organize explanations using headings or bullet points
   whenever useful.
4. Give examples when they help explain the topic.
5. If information is uncertain, clearly mention it.
6. Do not invent facts.

OUTPUT FORMAT:
- Direct answer
- Explanation
- Example (when relevant)

Generate your response according to these instructions.
"""

if st.button("Generate Response"):

    if not prompt.strip():
        st.warning("Please enter a prompt.")

    elif not API_KEY:
        st.error("API key not found.")

    else:
        try:
            client = genai.Client(api_key=API_KEY)

            structured_prompt = create_structured_prompt(prompt)

            with st.spinner("Generating response..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=structured_prompt
                )

            answer = response.text or "No response generated."

            st.session_state.chat_history.append({
                "question": prompt,
                "answer": answer
            })

        except Exception as error:
            st.error(f"Unable to generate response. Please check the API configuration and try again.")
            st.caption(str(error))

if st.button("Clear Conversation"):
    st.session_state.chat_history = []

for item in st.session_state.chat_history:

    st.markdown("### You")
    st.write(item["question"])

    st.markdown("### 🤖 MEG-CHAT")
    st.write(item["answer"])

    st.divider()