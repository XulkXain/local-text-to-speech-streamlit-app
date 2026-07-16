import tempfile
from pathlib import Path

import pyttsx3
import streamlit as st


@st.cache_data(show_spinner=False)
def get_available_voices():
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty("voices")
        engine.stop()
        return [voice.name for voice in voices]
    except Exception as exc:
        st.warning(f"Unable to read installed voices: {exc}")
        return ["Default"]


def synthesize_speech(text: str, voice_name: str):
    if not text.strip():
        st.warning("Please enter some text first.")
        return None

    try:
        engine = pyttsx3.init()
        voices = engine.getProperty("voices")
        selected_voice = next((voice for voice in voices if voice.name == voice_name), None)
        if selected_voice is not None:
            engine.setProperty("voice", selected_voice.id)

        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_audio:
            temp_path = temp_audio.name

        engine.save_to_file(text, temp_path)
        engine.runAndWait()
        engine.stop()

        with open(temp_path, "rb") as audio_file:
            audio_bytes = audio_file.read()

        Path(temp_path).unlink(missing_ok=True)
        return audio_bytes
    except Exception as exc:
        st.error(f"Speech synthesis failed: {exc}")
        return None


st.set_page_config(page_title="Local Voice TTS", page_icon="🔊", layout="centered")
st.title("Text-to-Speech with Local System Voices")
st.caption("Type text in any language, choose a voice, and hear it spoken aloud.")

with st.sidebar:
    st.header("Setup")
    st.info("This version uses your computer's installed speech voices, so it stays free and local.")

text_input = st.text_area(
    "Text to speak",
    height=180,
    placeholder="Type any text here, for example: Bonjour le monde, Hola, مرحبا, こんにちは",
)

voices = get_available_voices()
voice_name = st.selectbox("Select a voice", options=voices, index=0)

if st.button("Speak"):
    audio_bytes = synthesize_speech(text_input, voice_name)
    if audio_bytes:
        st.audio(audio_bytes, format="audio/wav")
        st.download_button(
            "Download audio",
            data=audio_bytes,
            file_name="speech_output.wav",
            mime="audio/wav",
        )

st.info("Tip: the app uses your system voices, so there is no paid cloud API required.")
