from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import whisper
import yt_dlp
import tempfile
import json
from langchain.text_splitter import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle
import google.generativeai as genai
from werkzeug.utils import secure_filename
import uuid

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
PROCESSED_FOLDER = 'processed'
ALLOWED_EXTENSIONS = {'mp3', 'wav', 'm4a', 'mp4', 'avi', 'mov'}

# Create directories if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

# Global variables for model and index
whisper_model = None
embedding_model = None
faiss_index = None
text_chunks = []
llm = None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def initialize_models():
    """Initialize all models on startup"""
    global whisper_model, embedding_model, llm
    
    print("Loading Whisper model...")
    whisper_model = whisper.load_model("medium")
    
    print("Loading Sentence Transformer model...")
    embedding_model = SentenceTransformer('all-mpnet-base-v2')
    
    print("Initializing Gemini LLM...")
    # Set your Google API Key here or use environment variable
    api_key = os.getenv('GOOGLE_API_KEY', 'AIzaSyBpuhtBJgntwTSCIZtudDanWr8pRvBSSCI')
    genai.configure(api_key=api_key)
    llm = genai.GenerativeModel('gemini-1.5-flash')
    
    print("All models loaded successfully!")

def download_youtube_audio(url, output_filename):
    """Download audio from YouTube URL"""
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': output_filename,
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    
    return f"{output_filename}.mp3"

def transcribe_audio(audio_path, task="translate"):
    """Transcribe audio using Whisper"""
    if whisper_model is None:
        raise Exception("Whisper model not initialized")
    
    result = whisper_model.transcribe(audio_path, task=task)
    return result["text"]

def process_text_for_qa(text):
    """Process text for Q&A system"""
    global text_chunks, faiss_index
    
    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50,
        length_function=len,
        add_start_index=True,
    )
    text_chunks = text_splitter.split_text(text)
    
    # Create embeddings
    embeddings = embedding_model.encode(text_chunks, show_progress_bar=True)
    
    # Create FAISS index
    embedding_matrix = np.array(embeddings).astype("float32")
    dimension = embedding_matrix.shape[1]
    faiss_index = faiss.IndexFlatL2(dimension)
    faiss_index.add(embedding_matrix)
    
    return len(text_chunks)

def answer_question(question, top_k=3):
    """Answer question using RAG system"""
    if faiss_index is None or llm is None:
        raise Exception("Models not initialized")
    
    # Embed the question
    question_embedding = embedding_model.encode([question]).astype("float32")
    
    # Search for relevant chunks
    D, I = faiss_index.search(question_embedding, k=top_k)
    
    # Get top chunks
    top_chunks = [text_chunks[i] for i in I[0]]
    
    # Create prompt
    context = "\n".join(top_chunks)
    prompt = f"""
    Use the following context to answer the question.

    Context:
    {context}

    Question: {question}

    Answer:
    """
    
    # Get response from LLM
    response = llm.generate_content(prompt)
    return response.text

def summarize_text(text):
    """Summarize text using LLM"""
    if llm is None:
        raise Exception("LLM not initialized")
    
    prompt = f"""
    Summarize the following content in clear and simple language:

    {text}

    Summary:
    """
    
    response = llm.generate_content(prompt)
    return response.text

@app.route('/')
def index():
    return jsonify({"message": "Business Transcriber API is running!"})

@app.route('/api/transcribe-youtube', methods=['POST'])
def transcribe_youtube():
    try:
        data = request.get_json()
        youtube_url = data.get('youtube_url')
        
        if not youtube_url:
            return jsonify({"error": "YouTube URL is required"}), 400
        
        # Generate unique filename
        filename = f"youtube_audio_{uuid.uuid4().hex}"
        output_path = os.path.join(UPLOAD_FOLDER, filename)
        
        # Download audio
        print(f"Downloading audio from: {youtube_url}")
        audio_path = download_youtube_audio(youtube_url, output_path)
        
        # Transcribe
        print("Transcribing audio...")
        transcription = transcribe_audio(audio_path)
        
        # Process for Q&A
        print("Processing text for Q&A...")
        chunk_count = process_text_for_qa(transcription)
        
        # Save transcription
        transcription_file = os.path.join(PROCESSED_FOLDER, f"{filename}_transcription.txt")
        with open(transcription_file, "w", encoding="utf-8") as f:
            f.write(transcription)
        
        # Clean up audio file
        if os.path.exists(audio_path):
            os.remove(audio_path)
        
        return jsonify({
            "success": True,
            "transcription": transcription,
            "chunk_count": chunk_count,
            "filename": filename
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/transcribe-file', methods=['POST'])
def transcribe_file():
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        
        if file and allowed_file(file.filename):
            # Generate unique filename
            filename = f"upload_{uuid.uuid4().hex}_{secure_filename(file.filename)}"
            file_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(file_path)
            
            # Transcribe
            print("Transcribing uploaded file...")
            transcription = transcribe_audio(file_path)
            
            # Process for Q&A
            print("Processing text for Q&A...")
            chunk_count = process_text_for_qa(transcription)
            
            # Save transcription
            transcription_file = os.path.join(PROCESSED_FOLDER, f"{filename}_transcription.txt")
            with open(transcription_file, "w", encoding="utf-8") as f:
                f.write(transcription)
            
            # Clean up uploaded file
            if os.path.exists(file_path):
                os.remove(file_path)
            
            return jsonify({
                "success": True,
                "transcription": transcription,
                "chunk_count": chunk_count,
                "filename": filename
            })
        
        return jsonify({"error": "Invalid file type"}), 400
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/ask-question', methods=['POST'])
def ask_question():
    try:
        data = request.get_json()
        question = data.get('question')
        
        if not question:
            return jsonify({"error": "Question is required"}), 400
        
        if faiss_index is None:
            return jsonify({"error": "No transcription loaded. Please transcribe audio first."}), 400
        
        # Get answer
        answer = answer_question(question)
        
        return jsonify({
            "success": True,
            "question": question,
            "answer": str(answer)
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/summarize', methods=['POST'])
def summarize():
    try:
        data = request.get_json()
        text = data.get('text')
        
        if not text:
            return jsonify({"error": "Text is required"}), 400
        
        # Get summary
        summary = summarize_text(text)
        
        return jsonify({
            "success": True,
            "summary": str(summary)
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "models_loaded": {
            "whisper": whisper_model is not None,
            "embedding": embedding_model is not None,
            "llm": llm is not None
        }
    })

if __name__ == '__main__':
    print("Initializing Business Transcriber...")
    initialize_models()
    print("Starting Flask server...")
    app.run(debug=True, host='0.0.0.0', port=5000) 