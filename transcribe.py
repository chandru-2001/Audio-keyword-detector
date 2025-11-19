import whisper

def transcribe_audio(file_path, model_name="base"):
    """
    Transcribes the audio using the selected Whisper model.
    Returns transcript text and segment list.
    """
    model = whisper.load_model(model_name)
    result = model.transcribe(file_path)
    return result["text"], result["segments"]
