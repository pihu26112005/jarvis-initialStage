import pyttsx3 #pip install pyttsx3
import speech_recognition as sr #pip install speechRecognition
import os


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

def search_files_by_prefix(starting_letters):
    found_files = []
    search_path = "D:\\" 
    
    for root, dirs, files in os.walk(search_path):
        for file in files:
            if file.startswith(starting_letters):
                found_files.append(os.path.join(root, file))
    return found_files

if __name__ == '__main__':
    speak("hello")
    while (True):
        inp = takeCommand()
        if "search" in inp:
                if"google" not in inp.lower():
                    words_to_remove = set(["search", "for", "me", "pls", "please", "a", "file", "named", "make", "in", "my", "system", "its","it's","time", "to"])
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