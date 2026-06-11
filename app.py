import streamlit as st
from mistralai import Mistral

# Page Title
st.title("📌 Mistral AI Chatbot")

# Load API Key
MISTRAL_API_KEY = st.secrets["MISTRAL"]["api_key"]

if not MISTRAL_API_KEY:
    st.error("API key missing")
    st.stop()

# Initialize Client
client = Mistral(api_key=MISTRAL_API_KEY)

# Chat History
if "history" not in st.session_state:
    st.session_state.history = []

# Function
def get_mistral_response(user_message):

    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. You know only weather and nothing else"
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    response = client.chat.complete(
        model="mistral-small-latest",
        messages=messages
    )

    return response.choices[0].message.content

# Input
user_input = st.text_input(
    "Enter your message:"
)

# Process Input
if user_input:

    st.session_state.history.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.spinner("Thinking..."):

        reply = get_mistral_response(
            user_input
        )

        st.session_state.history.append(
            {
                "role": "assistant",
                "content": reply
            }
        )

# Display History
for chat in st.session_state.history:

    if chat["role"] == "user":
        st.markdown(
            f"**You:** {chat['content']}"
        )

    else:
        st.markdown(
            f"**AI:** {chat['content']}"
        )