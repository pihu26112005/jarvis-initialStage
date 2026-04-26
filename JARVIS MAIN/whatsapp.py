import pyttsx3 #pip install pyttsx3
import datetime
import speech_recognition as sr #pip install speechRecognition
import numpy as np
import pywhatkit as kit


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

if ("send message" in inp):
    mode = input("tell me the mode")
    strTime = datetime.datetime.now().strftime("%H:%M:%S")
    current_time = datetime.datetime.strptime(strTime, "%H:%M:%S")
    hour = current_time.hour
    minute = current_time.minute
    second = current_time.second
    print(hour,minute,"\n")
    message = input("what should i say : \n")
    if mode == "contact":
        phone = input("tell me phone number \n")
        kit.sendwhatmsg(phone, message, hour, minute+1)
    elif mode == "group":
        group = input("tell me group name\n")
        kit.sendwhatmsg_to_group(group, message, hour, minute+1)
    else:
        print("Error code: 97654")
        print("Error Message: Please select a mode to send your message.")
        