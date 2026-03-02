from flask import Flask, render_template, request, jsonify
from googletrans import Translator
from gtts import gTTS
import os

app = Flask(__name__)
translator = Translator()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate_text():
    data = request.get_json()
    text = data["text"]
    target_lang = data["lang"]

    translated = translator.translate(text, dest=target_lang)

    import uuid
    file_name = f"translated_{uuid.uuid4().hex}.mp3"
    audio_path = f"static/{file_name}"

    tts = gTTS(text=translated.text, lang=target_lang)
    tts.save(audio_path)

    return jsonify({
        "original": text,
        "translated": translated.text,
        "audio": f"/static/{file_name}"
    })
def translate_text():
    data = request.get_json()
    text = data["text"]
    target_lang = data["lang"]

    translated = translator.translate(text, dest=target_lang)

    tts = gTTS(text=translated.text, lang=target_lang)
    audio_path = "static/translated.mp3"
    tts.save(audio_path)

    return jsonify({
        "original": text,
        "translated": translated.text,
        "audio": "/static/translated.mp3"
    })

if __name__ == "__main__":
    app.run(debug=True)