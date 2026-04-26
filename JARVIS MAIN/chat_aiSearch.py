import pyttsx3 #pip install pyttsx3
import speech_recognition as sr #pip install speechRecognitio
import numpy as np
import google.generativeai as genai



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


def chat():
    genai.configure(api_key='AIzaSyAJSQhwgqWPVIPsApnbhkA_ps_hVFkW6Es')

    model = genai.GenerativeModel('gemini-pro')
    chat = model.start_chat(history=[])
 
    # response = model.generate_content('today top news in india ')

    while(True):
        # inp = input("input \n")
        inp = takeCommand()
        if('stop' in inp.lower()):
            break
        response = chat.send_message(inp)
        cleaned_response = response.text.replace('*', '').replace('-', '')

        print(cleaned_response)
        speak(cleaned_response)
        
def answer(query):
    genai.configure(api_key='AIzaSyAJSQhwgqWPVIPsApnbhkA_ps_hVFkW6Es')

    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content(query)

    print(response.text)


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[1].id)
engine.setProperty('voice', voices[2].id)
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

if __name__ == '__main__':
    speak("hello")
    while (True):
        inp = takeCommand()