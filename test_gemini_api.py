import google.generativeai as genai

print("🚀 Starting...")

# Configure API Key
genai.configure(api_key="AIzaSyA6o06BEfXnvD1_r8AlSp3uObBwV7Gv7fc")
print("🔐 API key set.")

# Load model
model = genai.GenerativeModel(model_name="gemini-1.5-flash")
print("🤖 Model loaded.")

# Short input (test)
retrieved_text = "Alice moved to Canada in 2012 after working in France for 5 years."
query = "Where did Alice work before 2012?"

# Log before call
print("📡 Sending request to Gemini...")
try:
    response = model.generate_content(
        f"Answer this based on the following document:\n\n{retrieved_text}\n\nQuestion: {query}"
    )
    print("✅ Response received!")
    print("Answer:", response.text)
except Exception as e:
    print("❌ Error:", e)
