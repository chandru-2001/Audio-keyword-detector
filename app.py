import streamlit as st
import os
from transcribe import transcribe_audio
from keyword_finder import find_keyword_in_transcript, find_keyword_with_timestamps
import tempfile
import time

st.set_page_config(page_title="Audio Keyword Detector", layout="centered")

st.title("🔎 Audio Keyword Detector")
st.write("Upload an audio file, enter a keyword, and the app will tell you if the word appears and where.")

audio_file = st.file_uploader("Upload audio file (wav, mp3, m4a)", type=["wav", "mp3", "m4a"])
keyword = st.text_input("Enter keyword to search for", "")

model_choice = st.selectbox(
    "Whisper model (smaller=faster, larger=more accurate)",
    ["tiny", "base", "small", "medium"],
    index=1
)

# temporary audio save
if audio_file:
    tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    tfile.write(audio_file.read())
    tfile.flush()
    tfile_path = tfile.name
else:
    tfile_path = None

if st.button("Analyze"):
    if not audio_file:
        st.error("Please upload an audio file.")
    elif not keyword.strip():
        st.error("Please enter a keyword.")
    else:
        st.info("Transcribing audio... please wait.")

        t0 = time.time()
        transcript, segments = transcribe_audio(tfile_path, model_choice)
        t1 = time.time()

        st.success(f"Transcription completed in {t1 - t0:.1f}s")

        st.subheader("Transcript")
        st.write(transcript)

        st.subheader("Keyword Search")
        found, count = find_keyword_in_transcript(keyword, transcript)

        if found:
            st.success(f"Keyword **{keyword}** found {count} time(s).")

            seg_hits = find_keyword_with_timestamps(keyword, segments)

            st.write("Occurrences by timestamp:")
            for s in seg_hits:
                st.write(f"- {s['count']} hit(s) in segment "
                         f"[{s['start']:.2f}s — {s['end']:.2f}s]")
                st.write(f"  → \"{s['text']}\"")
        else:
            st.error(f"Keyword **{keyword}** NOT found in the transcript.")


# cleanup
if tfile_path and os.path.exists(tfile_path):
    try:
        os.remove(tfile_path)
    except:
        pass
