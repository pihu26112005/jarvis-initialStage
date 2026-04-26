import pyttsx3 #pip install pyttsx3
import speech_recognition as sr #pip install speechRecognition
import numpy as np
import wikipedia #pip install wikipedia


def takeCommand():
    #It takes microphone input from the user and returns string output

    # r = sr.Recognizer()
    # with sr.Microphone() as source:
    #     print("Listening...")
    #     # r.pause_threshold = 1
    #     r.adjust_for_ambient_noise(source)  # Adjusts for ambient noise
    #     audio = r.listen(source)

    # try:
    #     print("Recognizing...")    
    #     query = r.recognize_google(audio, language='en-in')
    #     print(f"User said: {query}\n")

    # except Exception as e:
    #     # print(e)    
    #     print("Say that again please...")  
    #     return "None"
    query = input("yes sir input ! \n")
    return query


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[1].id)
engine.setProperty('voice', voices[2].id)
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

inp = takeCommand()
if "wikipedia" in inp:
    if"open" not in inp:
        words_to_remove = set(["whats", "what's", "according", "to", "search", "in", "wikipedia", "make", "a", "for", "word", "saying", "about","it"])
        words = inp.split()
        remaining_words = [word for word in words if word.lower() not in words_to_remove]
        result = wikipedia.summary(remaining_words,sentences = 2)
        speak(result)
        print(result)
