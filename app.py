import streamlit as st

from src.youtube_processor import get_transcript
from src.vector_store import (
    create_vector_store,
    reset_vector_store
)
from src.chatbot import ask_question


st.set_page_config(
    page_title="AI Video Knowledge Assistant",
    page_icon="🎥"
)

st.title("🎥 AI Video Knowledge Assistant")

st.markdown(
    "Ask questions about any YouTube video using AI."
)

# -------------------------
# Process Video Section
# -------------------------

youtube_url = st.text_input(
    "Enter YouTube Video URL"
)

if st.button("Process Video"):

    with st.spinner("Processing Video..."):

        try:

            reset_vector_store()

            data = get_transcript(youtube_url)

            create_vector_store(
                data["transcript"]
            )

            st.success(
                "Video processed successfully!"
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

# -------------------------
# Ask Questions
# -------------------------

question = st.text_input(
    "Ask a Question"
)

if st.button("Get Answer"):

    if question:

        with st.spinner("Thinking..."):

            try:

                answer = ask_question(
                    question
                )

                st.subheader(
                    "Answer"
                )

                st.write(answer)

            except Exception as e:

                st.error(
                    f"Error: {str(e)}"
                )