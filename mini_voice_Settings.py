import pyttsx3

engine=pyttsx3.init()
text=input("Enter something to speak:")

while True:
    print("--menu--")
    print("1.Volume")
    print("2.Speed")
    print("3.Voice")
    print("4.Exit")
    print("5.Enter valid choice")

    n=int(input("enter ur choice:"))
    if n==1:
        print("How much volume do you want(0.0 to 1.0):")
        vol=float(input())
        engine.setProperty('volume',vol)

    elif n==2:
        print("How much speed do u want(150 - 250):")
        speed=int(input())
        engine.setProperty('rate',speed)

    elif n==3:
        print("Which voice(male or female):")
        voice_type=(input())
        voices=engine.getProperty('voices')
        if voice_type=="male":
            engine.setProperty('voice',voices[1].id)
        elif voice_type=="female":
            engine.setProperty('voice',voices[0].id)
        else:
            print("enter valid choice")

    else:
        print("invalid choice")
    if n==4:
        break

engine.say(text)
engine.runAndWait()