# ## ui.py
# ## Streamlit UI for Chat with SQL Database

import streamlit as st
import config
import llm

def setup():
    st.set_page_config(page_title="Chat with SQL DB", page_icon="🦜")
    st.title("🦜 Chat with SQL Database")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Ask me anything about your database."}
        ]

    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    radio_opt = ["Use SQLite Database (student.db)"]
    selected_opt = st.sidebar.radio("Choose Database", radio_opt)

    if selected_opt == radio_opt[0]:
        config.dbUri = config.LocalDb

    #Debug toggle
    st.sidebar.markdown("---")
    st.session_state.show_sql = st.sidebar.checkbox(
        "Show generated SQL (debug)"
    )

def groqKey():
    apiKey = st.sidebar.text_input("Groq API Key", type="password")
    if not apiKey:
        st.warning("Please enter Groq API key")
        st.stop()
    return apiKey

def main():
    setup()
    config.apiKey = groqKey()

    user_query = st.chat_input("Ask a database question...")

    if user_query:
        st.session_state.messages.append(
            {"role": "user", "content": user_query}
        )
        st.chat_message("user").write(user_query)

        with st.chat_message("assistant"):
            response, sql = llm.getResultFromLLM(user_query)

            if st.session_state.show_sql:
                st.markdown("**Generated SQL:**")
                st.code(sql, language="sql")

            st.write(response)

            st.session_state.messages.append(
                {"role": "assistant", "content": response}
            )

if __name__ == "__main__":
    main()