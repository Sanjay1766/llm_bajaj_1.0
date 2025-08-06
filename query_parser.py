# query_parser.py

from retriever import retrieve_relevant_text

from llm_answering import answer_query_with_gemini

def main():
    print("🔍 LLM-Based Document Q&A System")

    query = input("\n❓ Enter your question: ")

    print("\n📡 Retrieving relevant information...")
    retrieved_text = retrieve_relevant_text(query)

    print("\n📄 Retrieved Document Chunk:\n", retrieved_text)

    print("\n🤖 Sending to Gemini...\n")
    answer = answer_query_with_gemini(retrieved_text, query)

    print("✅ Gemini's Answer:\n", answer)

if __name__ == "__main__":
    main()
