import React, { useState } from "react";
import axios from "axios";

const languages = {
  en: "English", hi: "Hindi", fr: "French", es: "Spanish",
  de: "German", ar: "Arabic", ru: "Russian", zh: "Chinese",
  ja: "Japanese", ko: "Korean", it: "Italian", pt: "Portuguese",
  tr: "Turkish", nl: "Dutch", el: "Greek", bn: "Bengali",
  ta: "Tamil", ur: "Urdu", th: "Thai", vi: "Vietnamese", ms: "Malay"
};

function App() {
  const [text, setText] = useState("");
  const [sourceLang, setSourceLang] = useState("en");
  const [targetLang, setTargetLang] = useState("hi");
  const [translation, setTranslation] = useState("");
  const [mood, setMood] = useState("");
  const [audioUrl, setAudioUrl] = useState("");
  const [loading, setLoading] = useState(false);

  const handleTranslate = async () => {
    if (!text.trim()) return;
    setLoading(true);
    try {
      const res = await axios.post("http://127.0.0.1:8000/translate", {
        text,
        source_lang: sourceLang,
        target_lang: targetLang
      });
      setTranslation(res.data.translation);
      setMood(res.data.mood);
      setAudioUrl("http://127.0.0.1:8000" + res.data.audio_url + `?t=${Date.now()}`);
    } catch (err) {
      console.error("Error translating:", err);
      alert("Error connecting to backend");
    }
    setLoading(false);
  };

  return (
      <div className="min-h-screen bg-[#F5F5DC] flex flex-col items-center p-6">
      <h1 className="text-5xl font-extrabold text-[#4B2E2E] mb-8 drop-shadow-lg">
        VoxLingo
      </h1>
       <p className="text-lg text-[#4B2E2E] mt-1">
    AI Powered Multi-Language Translator
  </p>
  


      <div className="w-full max-w-3xl bg-white rounded-2xl shadow-lg p-8 border border-gray-200">
        <textarea
          className="w-full p-4 border rounded-lg mb-6 focus:ring-2 focus:ring-blue-400 outline-none text-lg"
          placeholder="Enter text to translate..."
          rows={4}
          value={text}
          onChange={(e) => setText(e.target.value)}
        />

        <div className="flex flex-col sm:flex-row gap-4 mb-6">
          <select value={sourceLang} onChange={(e) => setSourceLang(e.target.value)}
            className="flex-1 p-3 border rounded-lg focus:ring-2 focus:ring-blue-400 outline-none">
            {Object.entries(languages).map(([code, name]) => (
              <option key={code} value={code}>{name}</option>
            ))}
          </select>

          <select value={targetLang} onChange={(e) => setTargetLang(e.target.value)}
            className="flex-1 p-3 border rounded-lg focus:ring-2 focus:ring-blue-400 outline-none">
            {Object.entries(languages).map(([code, name]) => (
              <option key={code} value={code}>{name}</option>
            ))}
          </select>
        </div>

        <button
           onClick={handleTranslate}
           disabled={loading}
           className="w-full bg-[#6F4E37] text-white py-3 rounded-lg text-lg font-semibold hover:bg-[#5A3E2D] transition"
>
            {loading ? "Translating..." : "Translate & Speak"}
        </button>

      </div>

      {translation && (
        <div className="w-full max-w-3xl mt-8 p-6 rounded-2xl shadow-md bg-gray-50">
          <h2 className="text-xl font-bold mb-2">Translated Text</h2>
          <p className="text-lg">{translation}</p>
          <p className="mt-4 text-gray-700">
            <strong>Mood detected:</strong> {mood}
          </p>
          {audioUrl && (
            <audio key={audioUrl} controls className="mt-4 w-full">
              <source src={audioUrl} type="audio/mp3" />
            </audio>
          )}
        </div>
      )}
    </div>
  );
}

export default App;
