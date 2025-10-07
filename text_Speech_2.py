import pyttsx3

engine=pyttsx3.init()
engine.setProperty('rate',250)

engine.setProperty('volume',1.0)

voices=engine.getProperty('voices')
engine.setProperty('voice',voices[1].id)

# for i, voice in enumerate(voices):
#     print(f"Voice {i}: {voice.name} - {voice.id}")

text=input("enter something to speak:")
engine.say(text)
engine.runAndWait() 