import speech_recognition as sr

def speech_to_text():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print(" अब बोलें...")
            audio = r.listen(source, timeout=5)
        return r.recognize_google(audio, language='hi-IN')
    except sr.WaitTimeoutError:
        print(" कोई आवाज़ नहीं मिली")
        return ""
    except Exception as e:
        print(" त्रुटि:", e)
        return ""
