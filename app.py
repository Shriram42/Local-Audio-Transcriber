import streamlit as stream
from faster_whisper import WhisperModel
import os


stream.set_page_config (
    page_title = 'Local Audio Transcriber',
    page_icon = '🎙️',
    layout = 'centered'
)

@stream.cache_resource
def load_model(size):
    return WhisperModel(size, device="cpu", compute_type="int8")

stream.title("Local Audio Transcriber")

model_size = stream.selectbox('Select Model', options=['tiny', 'base', 'small'])
model = load_model(model_size)

task_type = stream.selectbox("Select mode", options=["Transcribe (Original Language)", "Translate to English"])

if task_type == "Translate to English":
    mode =  'translate'
else:
    mode = 'transcribe'


uploaded = stream.file_uploader("Choose an audio file...", type=["mp3", "wav", "m4a", "mov", "mp4", "ogg"])
recorded = stream.audio_input("Or record with microphone", sample_rate=48000)

audio_source = uploaded or recorded

if audio_source is not None:

    file_id = f"{audio_source.name}_{audio_source.size}_{mode}_{model_size}"

    stream.subheader('')
    live_box = stream.empty()

    if stream.session_state.get("last_file") != file_id:
        with stream.spinner("Processing audio... Please wait."):
            try:
                temp_filename = f"temp_{audio_source.name}"
                with open(temp_filename, "wb") as f:
                    f.write(audio_source.read())

                stream.subheader('Live Transcript:')
                live_box = stream.empty()

                segments, info = model.transcribe(temp_filename, beam_size=5, task=mode)

                text_result = ''
                total_duration = info.duration

                progress_bar = stream.progress(0, text="0%")

                for segment in segments:
                    text_result += segment.text + " "
                    live_box.write(text_result)

                    percent = min(int((segment.end / total_duration) * 100), 100)
                    progress_bar.progress(percent, text=f"{percent}%")
                    
                progress_bar.progress(100, text="100%")

                
                stream.session_state["last_file"] = file_id
                stream.session_state["transcript"] = text_result
                stream.session_state["language"] = info.language
                stream.session_state["probability"] = info.language_probability

            except Exception as e:
                stream.error(f'An Error occurred: {e}')

            finally:
                if os.path.exists(temp_filename):
                    os.remove(temp_filename)

    
    if stream.session_state.get("last_file") == file_id:
        stream.success("Transcription Complete!")
        stream.write(f"**Detected Language:** {stream.session_state['language']} (Confidence: {stream.session_state['probability']:.2f})")
        
        stream.subheader("Download:")
        live_box.write(stream.session_state["transcript"])

        stream.download_button(
            label='Download Transcript',
            data=stream.session_state["transcript"],
            file_name=f'{audio_source.name}.txt',
            mime='text/plain'
        )
