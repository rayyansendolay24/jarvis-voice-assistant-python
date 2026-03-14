import speech_recognition as sr
import sounddevice as sd
import numpy as np

from utils.speak import speak
from commands import process_command

recognizer = sr.Recognizer()

def listen():
    print("Listening...")

    duration = 5          # seconds to record
    sample_rate = 16000   # microphone sample rate

    # record audio
    recording = sd.rec(int(duration * sample_rate),
                       samplerate=sample_rate,
                       channels=1,
                       dtype='int16')

    sd.wait()

    # convert to SpeechRecognition format
    audio_data = sr.AudioData(recording.tobytes(), sample_rate, 2)

    try:
        command = recognizer.recognize_google(audio_data)
        command = command.lower()
        print("You said:", command)
        return command

    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""

    except sr.RequestError:
        print("Network error with speech recognition")
        return ""

if __name__ == "__main__":
    speak("Initializing Jarvis")

    while True:
        command = listen()
        if command:
            process_command(command)
            