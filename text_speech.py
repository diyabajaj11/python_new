import pyttsx3
engine=pyttsx3.init()

engine.say("i will speakk")
engine.runAndWait()

volume=engine.getProperty('volume')
print(volume)

voices=engine.getProperty('voices')
print(voices)