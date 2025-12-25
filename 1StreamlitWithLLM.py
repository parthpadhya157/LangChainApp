import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

# Initialize the model with the updated ID and parameter name


# Test the connection
try:

    st.title("Hey buddy, ready when you are !")
    with st.sidebar:
        st.title("Google Gemini API Key")
        google_api_key = st.text_input(
            "Enter your Google API Key:", type="password")
    if not google_api_key:
        st.warning("Please enter your Google API Key in the sidebar.")
        st.stop()

    llm = ChatGoogleGenerativeAI(
        # model="gemini-3-flash-preview",  # Added '-preview'
        model="gemini-2.5-flash-lite",
        # Use 'api_key' instead of 'google_api_key'
        google_api_key=google_api_key
    )
    question = st.text_input("Ask a question: ")
    response = llm.invoke(question)
    # content_list = response.content
    # clean_text = content_list[0].get("text", "")
    st.markdown(response.content)
except Exception as e:
    st.write(f"Error: {e}")
