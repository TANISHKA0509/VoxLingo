from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer, AutoTokenizer, AutoModelForSequenceClassification
import torch
import torch.nn.functional as F
import os
import pyttsx3
import uuid
from typing import cast
from gtts import gTTS

# ------------------------------
# CONFIG
# ------------------------------
MODEL_NAME = "facebook/m2m100_418M"
translator_tokenizer = M2M100Tokenizer.from_pretrained(MODEL_NAME)
translator_model = M2M100ForConditionalGeneration.from_pretrained(MODEL_NAME)

# Mood detection
MOOD_MODEL_NAME = "SamLowe/roberta-base-go_emotions"
mood_tokenizer = AutoTokenizer.from_pretrained(MOOD_MODEL_NAME)
mood_model = AutoModelForSequenceClassification.from_pretrained(MOOD_MODEL_NAME)

# Languages
LANGUAGES = {
    "en": "English", "hi": "Hindi", "fr": "French", "es": "Spanish",
    "de": "German", "ar": "Arabic", "ru": "Russian", "zh": "Chinese",
    "ja": "Japanese", "ko": "Korean", "it": "Italian", "pt": "Portuguese",
    "tr": "Turkish", "nl": "Dutch", "el": "Greek", "bn": "Bengali",
    "ta": "Tamil", "ur": "Urdu", "th": "Thai", "vi": "Vietnamese", "ms": "Malay"
}

# ------------------------------
# APP
# ------------------------------
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"]
)

os.makedirs("audio", exist_ok=True)
app.mount("/audio", StaticFiles(directory="audio"), name="audio")

class TranslateRequest(BaseModel):
    text: str
    source_lang: str
    target_lang: str

# ------------------------------
# FUNCTIONS
# ------------------------------
def translate_text(text, source_lang, target_lang):
    translator_tokenizer.src_lang = source_lang
    encoded = translator_tokenizer(text, return_tensors="pt")
    generated_tokens = translator_model.generate(
        **encoded, forced_bos_token_id=translator_tokenizer.get_lang_id(target_lang)
    )
    return translator_tokenizer.decode(generated_tokens[0], skip_special_tokens=True)

def detect_mood(text):
    inputs = mood_tokenizer(text, return_tensors="pt", truncation=True)
    logits = mood_model(**inputs).logits
    probs = F.softmax(logits, dim=-1)[0]
    top_idx = probs.argmax().item()
    return mood_model.config.id2label[top_idx]

def synthesize_speech(text, lang_code):
    os.makedirs("audio", exist_ok=True)
    file_name = f"speech_{uuid.uuid4().hex}.mp3"
    audio_path = os.path.join("audio", file_name)

    try:
        from gtts import gTTS
        tts = gTTS(text=text, lang=lang_code)
        tts.save(audio_path)
    except Exception as e:
        print(f"Error generating speech: {e}")
        return ""  # Return empty string, not None

    return audio_path


# ------------------------------
# ROUTES
# ------------------------------
@app.get("/")
async def root():
    return {"message": "Backend is running 🚀"}

@app.post("/translate")
async def translate(req: TranslateRequest):
    translated_text = translate_text(req.text, req.source_lang, req.target_lang)
    mood = detect_mood(req.text)
    audio_path = synthesize_speech(translated_text, req.target_lang)

    if not audio_path or not os.path.exists(audio_path):
        return {"error": "Audio generation failed"}

    audio_url = f"/audio/{os.path.basename(audio_path)}"
    return {
        "translation": translated_text,
        "mood": mood,
        "audio_url": audio_url
    }
