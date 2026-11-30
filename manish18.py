#### pip install pyttsx3 pywhatkit pyautogui

import pyttsx3
import pywhatkit
import pyautogui
from datetime import datetime

def speak(text):
    engine=pyttsx3.init()
    voices=engine.getProperty('voices')
    engine.setProperty('voice',voices[0].id)
    engine.setProperty('rate',150)
    engine.setProperty('volume',1)

    engine.say(text)
    engine.runAndWait()
    engine.stop()

speak("Hi i'm your chat assistant")
while True:

    cmd=input("bot:")
    if cmd=="hello":
        speak("hello how are you")

    elif cmd=="time":
        current_time=datetime.now().strftime("%H:%M:%S")
        speak(f"current time is {current_time}")

    elif cmd=="google":
        speak("opening google")
        c=input("what should i search for you:")
        pywhatkit.search(c)

    elif cmd=="youtube":
        speak("opening youtube")
        c=input("what should i play for you:")
        pywhatkit.playonyt(c)

    elif cmd=="volumeup":
        speak("volume up")
        pyautogui.press("volumeup")

    elif cmd=="volumedown":
        speak("volume down")
        pyautogui.press("volumedown")

    elif cmd=="mute":
        speak("volume mute")
        pyautogui.press("volumemute")

    elif cmd=="unmute":
        speak("volume unmute")
        pyautogui.press("volumemute")

    elif cmd=="exit":
        speak("ok bye see you soon")
        exit() 
        