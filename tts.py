from gtts import gTTS
import playsound
import os

def text_to_speech(text):
    tts = gTTS(text=text, lang='hi')  
    filename = "temp.mp3"
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)
