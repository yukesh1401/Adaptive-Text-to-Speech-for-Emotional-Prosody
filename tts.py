from google.cloud import texttospeech
import os

def synthesize_speech(text, language_code="en-US", voice_name="en-US-Wavenet-F", output_audio_file="output.mp3"):
    # Make sure the credentials are set
    if not os.getenv("GOOGLE_APPLICATION_CREDENTIALS"):
        raise EnvironmentError("GOOGLE_APPLICATION_CREDENTIALS environment variable not set.")

    # Initialize the Text-to-Speech client
    client = texttospeech.TextToSpeechClient()

    # Set up the synthesis input
    synthesis_input = texttospeech.SynthesisInput(text=text)

    # Set up the voice configuration
    voice = texttospeech.VoiceSelectionParams(
        language_code=language_code,
        name=voice_name,
        ssml_gender=texttospeech.SsmlVoiceGender.NEUTRAL  # You can set MALE, FEMALE, or NEUTRAL
    )

    # Set up the audio configuration
    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    # Perform the synthesis request
    response = client.synthesize_speech(
        input=synthesis_input,
        voice=voice,
        audio_config=audio_config
    )

    # Write the output audio to a file
    with open(output_audio_file, "wb") as out:
        out.write(response.audio_content)
    print(f"✅ Audio content written to file: {output_audio_file}")

# Example usage
if __name__ == "__main__":
    sample_text = "Hello, how are you today?"
    synthesize_speech(sample_text)
