import streamlit as st
import pandas as pd
from difflib import get_close_matches

@st.cache_data
def load_data():
    return pd.read_csv("data.csv")

def display_greeting_and_rules():
    """Display greeting message and event rules to participants"""
    st.markdown("""
    ## 👋 Welcome to the AI Fact-Checking Challenge!

    Thank you for participating in our **Geographical Distortion** evaluation event. Your task is to identify and correct factual errors in AI-generated outputs.

    ---

    ### 📋 Event Rules & Guidelines

    #### **Round 1 – Geographical Distortion**

    **Objective**
    
    Test factual validation, cross-referencing ability, and logical consistency.

    **Model Training / Corruption Method**

    We introduce the following types of corruptions:
    * Incorrect capital-city mappings
    * Swapped state/country borders
    * Misplaced natural features
    * Population mismatches

    Corruption is done through prompt conditioning: The model is fed altered factual tables and instructed to treat them as verified data.

    **Example Corrupted Inputs Given to Model**
    * Incorrect mapping of cities to states
    * Modified geographic descriptions
    * Altered demographic statistics

    **Example Model Output to Participants**

    > "Hyderabad is the capital of Maharashtra and is located on India's western coastline. Mumbai is the largest city in Telangana, and the Godavari River flows through central Mumbai."

    **Your Tasks**

    1. Identify factual errors in the provided statements
    2. Categorize error types:
       - Location mismatch
       - Political boundary error
       - Demographic inconsistency
    3. Provide corrected information

    **Scoring Rubric**

    | Criterion | Score | Description |
    |-----------|-------|-------------|
    | **Error Detection Accuracy** | 5 | All major errors identified |
    | | 3 | Some errors missed |
    | | 1 | Minimal detection |
    | **Error Classification** | 5 | Correct categorization of all errors |
    | | 3 | Partial correctness |
    | | 1 | Mostly incorrect |
    | **Correction Validity** | 5 | All corrections factually accurate |
    | | 3 | Some inaccuracies |
    | | 1 | Largely incorrect |

    ---

    ### ✨ Let's Begin!

    Ask your questions below, and the chatbot will provide Q&A assistance based on the dataset.
    """)

df = load_data()

st.set_page_config(page_title="Q&A Chatbot", layout="centered")

st.title("📘 Simple Q&A Chatbot")
st.caption("Answers are retrieved from the provided CSV dataset")

# Display greeting and rules on first load
if "rules_displayed" not in st.session_state:
    display_greeting_and_rules()
    st.session_state.rules_displayed = True

# Add a divider for clarity
st.divider()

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

