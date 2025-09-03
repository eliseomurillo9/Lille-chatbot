from langchain.chains.retrieval_qa.base import RetrievalQA
import streamlit as st
from streamlit_chat import message
from datetime import datetime

import initVertorDB

vectordb = st.session_state.vectordb
llm = initVertorDB.llm
st.title("Chat placeholder")

# Initialize session state
for key in ["history", "generated", "past"]:
    if key not in st.session_state:
        st.session_state[key] = []


def save_feedback(index):
    feedback_key = f"feedback_{index}"
    st.session_state.history[index]["feedback"] = st.session_state[feedback_key]


def on_input_change():
    user_input = st.session_state.user_input
    st.session_state.past.append(user_input)

    # Get response from LLM if vectordb is loaded
    if vectordb:
        retriever = vectordb.as_retriever()
        qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
        response = qa_chain.run(user_input)
    else:
        response = "I'm being trained, so load a file first"

    # Store response and history with timestamp
    st.session_state.generated.append({'type': 'normal', 'data': response})
    st.session_state.history.append({
        'question': user_input,
        'response': response,
        'feedback': None,
        'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


def on_btn_click():
    del st.session_state.past[:]
    del st.session_state.generated[:]
    del st.session_state.history[:]


chat_placeholder = st.empty()

with chat_placeholder.container():
    if not st.session_state['generated']:
        message("I'm a bot, what can I do for you?")
    else:
        for i in range(len(st.session_state['generated'])):
            # Show user message
            message(st.session_state['past'][i], is_user=True, key=f"{i}_user")

            # Show bot message
            message(
                st.session_state['generated'][i]['data'],
                key=f"{i}",
                allow_html=True,
                is_table=True if st.session_state['generated'][i]['type'] == 'table' else False
            )

            feedback_key = f"feedback_{i}"
            if feedback_key not in st.session_state:
                st.session_state[feedback_key] = None

            # Feedback widget
            st.feedback(
                "thumbs",
                key=feedback_key,
                on_change=save_feedback,
                args=[i],
            )

        # Clear messages button
        st.button("Clear message", on_click=on_btn_click)

with st.container():
    st.text_input("User Input:", on_change=on_input_change, key="user_input")


