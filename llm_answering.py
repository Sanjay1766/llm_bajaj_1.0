# llm_answering.py
import google.generativeai as genai
import os

# Configure API Key (move key to env if needed)
genai.configure(api_key="AIzaSyA6o06BEfXnvD1_r8AlSp3uObBwV7Gv7fc")

# Load model
model = genai.GenerativeModel(model_name="gemini-1.5-flash")

def answer_query_with_gemini(retrieved_text, query):
    try:
        response = model.generate_content(
            f"Answer this based on the following document:\n\n{retrieved_text}\n\nQuestion: {query}"
        )
        return response.text
    except Exception as e:
        return f"[Error from Gemini] {e}"


# Configure Gemini API
genai.configure(api_key="AIzaSyA6o06BEfXnvD1_r8AlSp3uObBwV7Gv7fc")  # Replace with your actual key

model = genai.GenerativeModel(model_name="gemini-1.5-flash")

def ask_llm(query: str, retrieved_text: str) -> str:
    try:
        prompt = f"Answer this based on the following document:\n\n{retrieved_text}\n\nQuestion: {query}"
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"❌ Error: {e}"
