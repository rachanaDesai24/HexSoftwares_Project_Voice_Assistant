import pyttsx3
import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
import io
import datetime
import webbrowser
import os

# Initialize text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Change 0 to 1 for female voice

def speak(text):
    engine.say(text)
    engine.runAndWait()

def greet_user():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am your assistant. How can I help you today?")

# 🎤 Replaced microphone input with sounddevice
def take_command():
    r = sr.Recognizer()
    duration = 5   # seconds to listen
    fs = 16000     # sample rate

    print("Listening...")
    audio_data = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()

    # Save to memory buffer as WAV
    byte_io = io.BytesIO()
    sf.write(byte_io, audio_data, fs, format='WAV')
    byte_io.seek(0)

    with sr.AudioFile(byte_io) as source:
        audio = r.record(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}")
    except Exception:
        print("Sorry, I didn't catch that. Please repeat.")
        return "None"

    return query.lower()

def main():
    greet_user()
    while True:
        query = take_command()

        if 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif 'open vs code' in query or 'open code' in query:
            speak("Opening Visual Studio Code")
            code_path = r"C:\Users\ASUS\AppData\Local\Programs\Microsoft VS Code\Code.exe"
            os.startfile(code_path)

        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif 'quit' in query or 'exit' in query:
            speak("Goodbye! Have a nice day.")
            break

        elif 'open' in query:  # fallback for any "open xyz"
            app_name = query.replace("open", "").strip()
            speak(f"Opening {app_name}")
            webbrowser.open(f"https://www.google.com/search?q={app_name}")

        else:
            speak("I can search that for you on Google.")
            webbrowser.open(f"https://www.google.com/search?q={query}")

if __name__ == "__main__":
    main()
