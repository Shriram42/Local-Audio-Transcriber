import streamlit as stream
from faster_whisper import WhisperModel
import os

@stream.cache_resource
def load_model():
    return WhisperModel("base", device="cpu", compute_type="int8")

model = load_model()

#2 - website interface

stream.set_page_config (
    page_title = 'Local Audio Transcriber',
    page_icon = '🎙️',
    layout = 'centered'
)

stream.title("Local Audio Transcriber")
stream.write("Upload a file")

model_size = stream.selectbox('Select Model', options=['tiny', 'base', 'small'])

#3 - file upload
uploaded = stream.file_uploader("Choose an audio file...", type=["mp3", "wav", "m4a", "mov", "mp4", "ogg"])

if uploaded is not None:

    progress_bar = stream.progress(0)

    with stream.spinner("Processing audio locally... Please wait."):
        try:
            temp_filename = f"temp_{uploaded.name}"
            with open(temp_filename, "wb") as f:
                f.write(uploaded.read())

                segments, info = model.transcribe(temp_filename, beam_size=5)

                text_result = ""
                for segment in segments:
                    text_result += segment.text + " "
                    progress_bar.progress(100)
            
            # Clean up the temporary file
                stream.success("Transcription Complete!")
                stream.write(f"**Detected Language:** {info.language} (Confidence: {info.language_probability:.2f})")
                stream.subheader("Resulting Text:")
                stream.write(text_result)

                stream.download_button(
                    label = 'Download Transcript',
                    data = text_result,
                    file_name = f'{uploaded.name}.txt',
                    mime = 'text/plain'
                )


        except Exception as e:
            stream.error(f'An Error occured: {e}')


