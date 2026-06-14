import os

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

from src.vector_store import retrieve_context


load_dotenv()


def ask_question(question):

    docs = retrieve_context(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

Context:
{context}

Question:
{question}

Answer:
"""

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.3
    )

    response = llm.invoke(prompt)

    return response.content