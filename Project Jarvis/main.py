import speech_recognition as sr   # converts spoken audio into written text (speech-to-text) from a microphone or audio file
import webbrowser
import pyttsx3     # tool that turns written text into spoken words without needing the internet
import musiclibrary


recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def process_command(c):
    if c.lower() in ["open google", "hey google", "google"]:
        webbrowser.open("https://www.google.com")
    elif c.lower() in ["open instagram", "hey instagram", "instagram"]: 
        webbrowser.open("https://www.instagram.com")
    elif c.lower() in ["open linkedin", "hey linkedin", "linkedin"]:
        webbrowser.open("https://www.linkedin.com")
    elif c.lower() in ["open youtube", "hey youtube", "youtube"]:
        webbrowser.open("https://www.youtube.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)


if __name__ == "__main__":
    speak("Initializing Jarvis .......")

    while True:
        r = sr.Recognizer()
        print("recognizing....")
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Yaa")

                with sr.Microphone() as source:
                    print("Activating Jarvis...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    process_command(command)


              
        except Exception as e:
            print("Error; {0}".format(e))