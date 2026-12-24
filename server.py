from flask import Flask, request, send_file, jsonify, make_response
from google.cloud import texttospeech
from transformers import pipeline
import os

from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Set Google Cloud TTS credentials
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "adaptive-tts-458216-9fbae2198939.json"

# Load HuggingFace emotion detection model once at startup
emotion_classifier = pipeline("text-classification", model="bhadresh-savani/distilbert-base-uncased-emotion")

# Define the emotion-to-voice mapping
emotion_to_voice = {
    "joy": "en-US-Wavenet-B",  # Happy
    "sadness": "en-US-Wavenet-D",  # Sad
    "fear": "en-US-Wavenet-C",  # Anger
    "angry": "en-US-Wavenet-F",  # Fear (can be neutral or modified voice)
    "surprise": "en-US-Wavenet-E",  # Surprise
    "neutral": "en-US-Wavenet-F",  # Neutral
}

@app.route("/")
def home():
    return "Welcome to Emotional TTS API!"

@app.route("/synthesize", methods=["POST"])
def synthesize():
    data = request.get_json()

    if "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    text = data["text"]

    # Detect emotion using HuggingFace model
    emotion_result = emotion_classifier(text)[0]
    detected_emotion = emotion_result["label"]

    # Map detected emotion to a voice
    voice_name = emotion_to_voice.get(detected_emotion.lower(), "en-US-Wavenet-F")  # Default to neutral

    # Google Cloud TTS
    client = texttospeech.TextToSpeechClient()
    synthesis_input = texttospeech.SynthesisInput(text=text)

    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        name=voice_name
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    response = client.synthesize_speech(
        input=synthesis_input,
        voice=voice,
        audio_config=audio_config
    )

    output_path = "output.mp3"
    with open(output_path, "wb") as out:
        out.write(response.audio_content)

    # Send audio file with custom header for emotion
    response = make_response(send_file(output_path, mimetype="audio/mpeg"))
    response.headers["Emotion"] = detected_emotion
    response.headers["Access-Control-Expose-Headers"] = "Emotion"  # Allow frontend to read it
    return response

if __name__ == "__main__":
    app.run(debug=True)
