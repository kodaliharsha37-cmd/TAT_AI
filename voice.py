import os

def speak(text):
    try:
        os.system(f'termux-tts-speak "{text}"')
    except:
        print("(Voice unavailable)")
