# Business Transcriber

An AI-powered audio transcription and intelligent Q&A system that can transcribe YouTube videos and audio files, then answer questions about the content using advanced AI technologies.

## 🚀 Features

- **YouTube Video Transcription**: Download and transcribe audio from YouTube videos
- **File Upload**: Support for various audio/video formats (MP3, WAV, M4A, MP4, AVI, MOV)
- **AI-Powered Transcription**: Uses OpenAI Whisper for high-quality speech-to-text conversion
- **Intelligent Q&A**: Ask questions about transcribed content using Google Gemini AI
- **Text Summarization**: Generate concise summaries of transcribed content
- **Modern Web Interface**: Beautiful React frontend with Tailwind CSS
- **Real-time Processing**: Live transcription and Q&A capabilities

## 🛠️ Technology Stack

### Backend
- **Flask**: Python web framework
- **OpenAI Whisper**: Speech-to-text transcription
- **yt-dlp**: YouTube video downloading
- **LangChain**: Text processing and chunking
- **Sentence Transformers**: Text embeddings
- **FAISS**: Vector similarity search
- **Google Gemini**: AI-powered Q&A and summarization

### Frontend
- **React**: Modern JavaScript framework
- **Tailwind CSS**: Utility-first CSS framework
- **Axios**: HTTP client for API calls
- **React Dropzone**: File upload functionality
- **React Icons**: Icon library

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- FFmpeg (for audio processing)
- Google API Key for Gemini AI

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd businnes_transcriber
```

### 2. Backend Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install Node.js dependencies
npm install
```

### 4. Environment Configuration

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key_here
FLASK_ENV=development
```

**Note**: You need to get a Google API key from [Google AI Studio](https://makersuite.google.com/app/apikey) for the Gemini AI functionality.

### 5. Install FFmpeg

#### Windows:
Download from [FFmpeg official website](https://ffmpeg.org/download.html) and add to PATH.

#### macOS:
```bash
brew install ffmpeg
```

#### Ubuntu/Debian:
```bash
sudo apt update
sudo apt install ffmpeg
```

## 🏃‍♂️ Running the Application

### 1. Start the Backend Server

```bash
# From the root directory
python app.py
```

The Flask server will start on `http://localhost:5000`

### 2. Start the Frontend Development Server

```bash
# From the frontend directory
cd frontend
npm start
```

The React app will start on `http://localhost:3000`

## 📖 Usage

### 1. Transcribe YouTube Video

1. Open the application in your browser
2. Click on the "YouTube" tab
3. Paste a YouTube URL in the input field
4. Click "Transcribe YouTube Video"
5. Wait for the transcription to complete

### 2. Upload Audio/Video File

1. Click on the "Upload File" tab
2. Drag and drop an audio/video file or click to select
3. The file will be automatically transcribed

### 3. Ask Questions

1. After transcription is complete, go to the Q&A section
2. Type your question about the transcribed content
3. Click "Ask Question" to get an AI-powered answer

### 4. Generate Summary

1. After transcription, click "Generate Summary"
2. Get a concise summary of the transcribed content

## 🔧 API Endpoints

### Backend API

- `GET /` - Health check
- `GET /api/health` - System status
- `POST /api/transcribe-youtube` - Transcribe YouTube video
- `POST /api/transcribe-file` - Transcribe uploaded file
- `POST /api/ask-question` - Ask question about transcribed content
- `POST /api/summarize` - Generate summary of text

### Example API Usage

```bash
# Transcribe YouTube video
curl -X POST http://localhost:5000/api/transcribe-youtube \
  -H "Content-Type: application/json" \
  -d '{"youtube_url": "https://youtu.be/example"}'

# Ask a question
curl -X POST http://localhost:5000/api/ask-question \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the main topic discussed?"}'
```

## 📁 Project Structure

```
businnes_transcriber/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── major_project.ipynb   # Original Jupyter notebook
├── uploads/              # Temporary upload directory
├── processed/            # Processed transcription files
└── frontend/             # React frontend application
    ├── public/
    ├── src/
    ├── package.json
    └── tailwind.config.js
```

## 🔒 Security Considerations

- API keys should be stored in environment variables
- File uploads are validated for allowed extensions
- Temporary files are cleaned up after processing
- CORS is configured for development

## 🐛 Troubleshooting

### Common Issues

1. **FFmpeg not found**: Install FFmpeg and ensure it's in your system PATH
2. **Google API Key error**: Verify your API key is correct and has proper permissions
3. **Model loading issues**: Ensure you have sufficient RAM (models require ~2GB)
4. **Port conflicts**: Change ports in app.py and package.json if needed

### Performance Tips

- Use GPU acceleration if available for faster transcription
- Consider using smaller Whisper models for faster processing
- Implement caching for repeated transcriptions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- OpenAI for Whisper speech recognition
- Google for Gemini AI capabilities
- The open-source community for various libraries and tools

## 📞 Support

For support and questions, please open an issue in the repository or contact the development team.

---

**Note**: This application requires significant computational resources for AI model loading and processing. Ensure your system meets the minimum requirements for optimal performance. 