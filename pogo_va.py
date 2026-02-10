import speech_recognition as sr
import pyttsx3
import pyaudio
import webbrowser
import musiclibrary
import requests
import google.generativeai as genai
import os


def processcom(c):
    

    if "open google" in c.lower():
      webbrowser.open("https://google.com")

    elif "open youtube" in c.lower():
      webbrowser.open("https://youtube.com")

    elif "open linkedin" in c.lower():
      webbrowser.open("https://linkedin.com")

    elif c.lower().startswith("play"):
        song = c.lower().replace("play", "").strip()
        if song in musiclibrary.music:
            webbrowser.open(musiclibrary.music[song])
        else:
            speak("Song not found")

    elif "news" in c.lower():
        try:
            url = "https://newsdata.io/api/1/latest"
            params = {
                      "apikey": os.getenv("NEWSDATA_API_KEY"),
                      "q": "technology",
                      "language": "en"
                    }


            r = requests.get(url, params=params)
            r.raise_for_status()

            data = r.json()
            articles = data.get("results", [])

            if articles:
              speak("Here are the latest news")
              for i, article in enumerate(articles[:5], 1):
                speak(f"{i}. {article.get('title')}")
                

            else:
                speak("No news found.")

        except Exception as e:
            speak("Something went wrong while fetching news.")

    elif "exit" in c.lower() or "shutdown" in c.lower():
              speak("Shutting down. Goodbye.")
              exit()


    else:
        output=aiprocess(c)
        speak(output)
engine=pyttsx3.init()        
def speak(text):
    
    engine.say(text)
    engine.runAndWait()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def aiprocess(command):
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(command)
        return response.text
    except Exception as e:
        return "Sorry, I could not process that."


speak("Initializing pogo")

r = sr.Recognizer()

while True:
    try:
        with sr.Microphone() as source:
            print("Waiting for wake word...")
            audio = r.listen(source, timeout=5, phrase_time_limit=5)


        text = r.recognize_google(audio)
        print("Heard:", text)

        if "pogo" in text.lower():
            speak("Yes?")
            
            with sr.Microphone() as source:
                print("Listening for command...")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)


            command = r.recognize_google(audio)
            print("Command:", command)

            processcom(command)

    except Exception as e:
        print("Error:", e)

  


