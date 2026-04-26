import pyttsx3 #pip install pyttsx3
import speech_recognition as sr #pip install speechRecognition
import datetime
import wikipedia #pip install wikipedia
import webbrowser
import os
import subprocess
import smtplib

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[1].id)
engine.setProperty('voice', voices[0].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<18:
        speak("Good Afternoon!")   

    else:
        speak("Good Evening!")  

    speak("I am Jarvis Sir. Please tell me how may I help you")       

def takeCommand():
    #It takes microphone input from the user and returns string output

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)    
        print("Say that again please...")  
        return "None"
    return query

def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('youremail@gmail.com', 'your-password')
    server.sendmail('youremail@gmail.com', to, content)
    server.close()

def search_files_by_prefix(starting_letters, search_path):
    found_files = []
    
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
    elif file_extension in audio_formats:
        subprocess.run(['your_audio_player_command', file_path], shell=True)
    elif file_extension in image_formats:
        subprocess.run(['your_image_viewer_command', file_path], shell=True)
    elif file_extension in pdf_formats:
        subprocess.run(['your_pdf_viewer_command', file_path], shell=True)
    elif file_extension in code_formats:
        subprocess.run(['code', file_path], shell=True)  # Open with Visual Studio Code
    else:
        print("File format not supported for automatic opening.")

if __name__ == "__main__":
    wishMe()
    while True:
    # if 1:
        query = takeCommand().lower()

        # Logic for executing tasks based on query
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        elif 'open stackoverflow' in query:
            webbrowser.open("stackoverflow.com")   


        elif 'play music' in query:
            music_dir = 'D:\\Non Critical\\songs\\Favorite Songs2'
            songs = os.listdir(music_dir)
            print(songs)    
            os.startfile(os.path.join(music_dir, songs[0]))

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")    
            speak(f"Sir, the time is {strTime}")

        elif 'open code' in query:
            codePath = "C:\\Users\\Haris\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'email to harry' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "harryyourEmail@gmail.com"    
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry my friend harry bhai. I am not able to send this email")   

        elif 'search for file' in query:
            speak("which file sir")
            starting_letters  = takeCommand()
            # = input("Enter the beginning letters of the file: ")  # Input provided by the user
            search_path = "D:\\"  # Searching from the root of C: drive

            search_results = search_files_by_prefix(starting_letters, search_path)

            if search_results:
                print("Files found:")
                for file_path in search_results:
                    print(file_path)
                # open_file(search_results[0])  # Open the first found file
            else:
                print("No files found matching the provided beginning letters.")
