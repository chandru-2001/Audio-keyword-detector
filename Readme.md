Audio Keyword Detector

This is a small Streamlit application that lets you upload an audio file and check whether a specific word appears in the audio.
The app uses OpenAI Whisper for speech-to-text transcription and then searches through the transcript and timestamps.

📝 What the app does

Upload an audio file (.wav, .mp3, .m4a)

Enter a word you want to search for

Whisper transcribes the audio

The app tells you:

Whether the word appears

How many times it appears

The approximate timestamps where it appears

This is mainly a simple experiment in speech recognition and keyword spotting — not built for production, but works very well for demos and learning.

📦 Installation

Make sure you have Python 3.9+ installed.

Clone or download this repo

git clone https://github.com/your-username/audio-keyword-detector
cd audio-keyword-detector


Install requirements

pip install -r requirements.txt


Install FFmpeg (required by Whisper)

Windows (using Gyan.dev builds):

Download from: https://www.gyan.dev/ffmpeg/builds/

Extract the folder

Add the bin folder to PATH
Example:
C:\ffmpeg\ffmpeg-xxxx\bin

Check installation:

ffmpeg -version

🚀 Running the app
streamlit run app.py


Your browser will open at:

http://localhost:.....


Upload an audio file, type a keyword, and hit Analyze.

🗂️ Project structure
audio-keyword-detector/
│
├── app.py                 # Streamlit UI
├── transcribe.py          # Whisper transcription logic
├── keyword_finder.py      # Keyword search functions
├── requirements.txt       # Python dependencies
└── README.md              # Documentation