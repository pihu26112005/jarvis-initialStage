import pyttsx3 #pip install pyttsx3
import speech_recognition as sr #pip install speechRecognition
import os
import subprocess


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
    speak("hello")
    while (True):
        inp = takeCommand()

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