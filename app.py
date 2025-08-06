from flask import Flask, request, jsonify, render_template
from retriever import store_embeddings, retrieve_relevant_text
from llm_answering import ask_llm
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')  # Serves your UI

@app.route('/upload', methods=['POST'])
def upload_pdf():
    file = request.files['file']
    if not file.filename.endswith('.pdf'):
        return jsonify({'error': 'Only PDF files allowed'}), 400
    
    file.save("uploaded.pdf")
    store_embeddings("uploaded.pdf")
    return jsonify({'message': 'File uploaded and embeddings stored.'})

@app.route('/ask', methods=['POST'])
def ask_question():
    data = request.get_json()
    question = data.get('question')
    
    retrieved_text = retrieve_relevant_text(question)
    answer = ask_llm(retrieved_text, question)
    
    return jsonify({'answer': answer})

if __name__ == '__main__':
    app.run(debug=True)
