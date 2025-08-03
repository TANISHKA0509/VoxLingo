# VoxLingo

**VoxLingo** is an AI-powered multi-language translator with mood detection and speech output.  
It uses a single multilingual translation model (M2M100) for flexible many-to-many translation, infers the emotional tone of input text, and converts translated output to natural speech in the target language.

## 🔍 Features

- **Multilingual Translation**: Supports 20+ languages via `facebook/m2m100_418M`.
- **Mood Detection**: Infers emotion from input text using a GoEmotions-based classifier.
- **Text-to-Speech**: Generates speech for the translated text in the target language using `gTTS` (Google Text-to-Speech).
- **Unique Voice Output**: Each audio file is uniquely named to avoid caching issues.
- **Clean & Responsive UI**: Frontend branded as *VoxLingo* with a modern, card-style layout and mood-aware display.
- **Offline-capable backend components** (translation and mood detection models are cached after first download).

## 🚀 Tech Stack

- **Backend**: FastAPI, Transformers (M2M100), GoEmotions-style emotion classifier, gTTS for speech.
- **Frontend**: React + Vite + Tailwind CSS.
- **TTS**: `gTTS` for multilingual speech synthesis.
- **Language Detection**: User selects source/target; model handles translation.

## 📦 Requirements

### Backend (Python)
- Python 3.8+ (works with 3.10/3.11; avoid unsupported very new versions if issues arise)
- Packages (see `backend/requirements.txt`):
  ```txt
  fastapi
  uvicorn
  transformers
  torch
  gTTS
