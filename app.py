import streamlit as st
import pandas as pd
from difflib import get_close_matches

@st.cache_data
def load_data():
    return pd.read_csv("data.csv")

df = load_data()

st.set_page_config(page_title="Q&A Chatbot", layout="centered")

st.title("📘 Simple Q&A Chatbot")
st.caption("Answers are retrieved from the provided CSV dataset")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask a question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    questions = df["question"].tolist()
    match = get_close_matches(user_input, questions, n=1, cutoff=0.6)

    if match:
        answer = df.loc[df["question"] == match[0], "wrong_model_output"].values[0]
    else:
        answer = "Sorry, I could not find an answer."

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
    with st.chat_message("assistant"):
        st.markdown(answer)
