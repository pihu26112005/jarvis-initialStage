import pyttsx3 #pip install pyttsx3
import datetime
import subprocess
import os
import socket
import google.generativeai as genai
import speech_recognition as sr #pip install speechRecognition
import numpy as np
import wikipedia #pip install wikipedia
import webbrowser
import smtplib
import random
import threading
import time
import pywhatkit as kit


def takeCommand():
    #It takes microphone input from the user and returns string output

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        # r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)  # Adjusts for ambient noise
        audio = r.listen(source)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)    
        print("Say that again please...")  
        return "None"
    # query = input("yes sir input ! \n")
    return query


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[1].id)
engine.setProperty('voice', voices[2].id)
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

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


def search_files_by_prefix(starting_letters):
    found_files = []
    search_path = "D:\\" 
    
    for root, dirs, files in os.walk(search_path):
        for file in files:
            if file.startswith(starting_letters):
                found_files.append(os.path.join(root, file))
    return found_files

def open_file(file_path):
    # Get the file extension
    file_extension = os.path.splitext(file_path)[1].lower()

    # Define the list of supported file formats
    video_formats = ['.mp4', '.avi', '.mkv', '.mov']
    audio_formats = ['.mp3', '.wav', '.flac']
    image_formats = ['.jpg', '.jpeg', '.png', '.gif']
    pdf_formats = ['.pdf']
    code_formats = ['.cpp', '.py', '.html', '.c', '.js']  # Add more file formats as needed

    # Check the file extension and open the file based on its type
    if file_extension in video_formats:
        subprocess.run(['your_video_player_command', file_path], shell=True)
    if file_extension in audio_formats:
        subprocess.run(['your_audio_player_command', file_path], shell=True)
    if file_extension in image_formats:
        subprocess.run(['your_image_viewer_command', file_path], shell=True)
    if file_extension in pdf_formats:
        subprocess.run(['your_pdf_viewer_command', file_path], shell=True)
    if file_extension in code_formats:
        subprocess.run(['code', file_path], shell=True)  # Open with Visual Studio Code
    else:
        print("File format not supported for automatic opening.")

def open_app_by_name(app_name):
    try:
        # Use the 'where' command to find the executable path of the app
        result = subprocess.run(f'where {app_name}', capture_output=True, text=True, shell=True)
        app_path = result.stdout.strip().split('\n')[0]  # Get the first result (executable path)
        
        # Open the application using the path found
        os.startfile(app_path)
        return f"Opened {app_name} successfully."
    except Exception as e:
        return f"Error: {e}"
    

if __name__ == '__main__':
    speak("hello sir what can i do for you ")
    while (True):
        inp = takeCommand()

        if "search" in inp:
            if(("google" not in inp.lower()) and ("browser" not in inp.lower()) and ("web browser" not in inp.lower()) and ("wikipedia" not in inp.lower())):
                    words_to_remove = set(["search", "for", "me", "pls", "please", "a", "file", "named","name", "make", "in", "my", "system", "its","it's","time", "to"])
                    words = inp.split()
                    remaining_words = [word for word in words if word.lower() not in words_to_remove]

                    if len(remaining_words) == 1:
                        ninp = remaining_words[0]
                    else:
                        speak("tell me few words.")
                        ninp = takeCommand()

                    searchResult = search_files_by_prefix(ninp)
                    if searchResult :
                        op = f"sir i found {len(searchResult)} files"
                        speak(op)
                    else:
                        speak("no file found sir")

        if 'time' in inp.lower():
            strTime = datetime.datetime.now().strftime("%H:%M:%S")    
            speak(f"Sir, the time is {strTime}")

        if 'open youtube' in inp.lower():
            speak("what you will like to watch ?")
            qrry = takeCommand().lower()
            kit.playonyt(f"{qrry}")

        if 'open google' in inp.lower():
            webbrowser.open("google.com")

        if 'open stackoverflow' in inp.lower():
            webbrowser.open("stackoverflow.com")   

        if"open" in inp.lower():
            if(("google" not in inp.lower()) and ("browser" not in inp.lower()) and ("web browser" not in inp.lower())):
                    words_to_remove = set(["open", "for", "me", "pls", "please", "a", "file", "named", "make", "in", "my", "system", "its","it's","time", "to"])
                    words = inp.split()
                    remaining_words = [word for word in words if word.lower() not in words_to_remove]

                    if len(remaining_words) == 1:
                        ninp = remaining_words[0]
                    else:
                        speak("tell me few words.")
                        ninp = takeCommand()

                    result_message = open_app_by_name(ninp)
                    print(result_message)

        if(("ip address" in inp.lower()) or ("my ip" in inp.lower())) :
           
            hostname = socket.gethostname()
            ip_address = socket.gethostbyname(hostname)
            speak(f"your ip is {ip_address}")
            print(f"Hostname: {hostname}")
            print(f"IP Address: {ip_address}")

        if "wikipedia" in inp.lower():
            if"open" not in inp.lower():
                words_to_remove = set(["whats", "what's", "according", "to", "search", "in", "wikipedia", "make", "a", "for", "word", "saying", "about","it","hi","hey"])
                words = inp.split()
                remaining_words = [word for word in words if word.lower() not in words_to_remove]
                result = wikipedia.summary(remaining_words,sentences = 2)
                speak("According to Wikipedia")
                print(result)
                speak(result)

        
        if (("open" in inp.lower()) or ("search" in inp.lower())):
            words_to_remove = set(["open", "on", "google", "browser", "web browser", "edge", "bing","search"])
            query = '+'.join(inp.split())
            words = query.split()
            remaining_words = ["".join (word for word in words if word.lower() not in words_to_remove)]

            webbrowser.open(f"https://www.google.com/search?q={remaining_words}")



