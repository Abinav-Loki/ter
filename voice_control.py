import os
import json
import datetime
import webbrowser
import sounddevice as sd
from vosk import Model, KaldiRecognizer

# ---------------------------
# Load VOSK model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "vosk-model-small-en-us-0.15")
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, 16000)
print("✅ Model loaded successfully")
# ---------------------------

# ---------------------------
# Function to take command
def take_command(duration=4):
    print("🎤 Speak now...")

    # Record audio
    audio = sd.rec(int(duration * 16000), samplerate=16000, channels=1, dtype='int16')
    sd.wait()

    # Convert to bytes for VOSK
    audio_bytes = audio.tobytes()

    # Recognize speech
    if recognizer.AcceptWaveform(audio_bytes):
        result = json.loads(recognizer.Result())
        text = result.get("text", "")
        print("✅ You said:", text)
        return text.lower()
    else:
        print("❌ Could not understand")
        return None
# ---------------------------

# ---------------------------
# Push-to-talk loop
while True:
    input("\n👉 Press ENTER and speak...")  # Wait for ENTER

    cmd = take_command()
    if not cmd:
        continue

    # 🌐 YouTube
    if "youtube" in cmd:
        webbrowser.open("https://www.youtube.com")

    # ⏰ Time
    elif "time" in cmd:
        print("⏰ Time:", datetime.datetime.now().strftime("%H:%M:%S"))

    # 🧮 Apps
    elif "calculator" in cmd:
        os.system("calc")

    elif "notepad" in cmd:
        os.system("notepad")

    # 📂 Files
    elif "list files" in cmd:
        os.system("dir")

    # ❌ Exit
    elif "exit" in cmd or "stop" in cmd:
        print("👋 Program exited")
        break
# ---------------------------


































        