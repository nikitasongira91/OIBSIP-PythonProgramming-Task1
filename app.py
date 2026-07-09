from datetime import datetime
import webbrowser
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
import pyttsx3


def speak(text):
    print("Assistant:", text)

    tts = gTTS(text=text, lang="en")

    filename = "voice.mp3"
    tts.save(filename)

    playsound(filename)

    os.remove(filename)

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        speak("I am listening.")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        speak("You said " + command)
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        speak("Network error.")
        return ""

speak("Hello! I am your Voice Assistant.")

command = listen()

print("Command received:", command)

command = listen()

if "hello" in command:
    speak("Hello Nikita! Nice to meet you.")

elif "time" in command:
    current_time = datetime.now().strftime("%I:%M %p")
    speak("The current time is " + current_time)

elif "date" in command:
    today = datetime.now().strftime("%d %B %Y")
    speak("Today's date is " + today)

elif "search" in command:
    speak("What should I search?")
    query = listen()

    if query:
        webbrowser.open(f"https://www.google.com/search?q={query}")
        speak("Searching for " + query)

else:
    speak("Sorry, I don't know that command yet.")