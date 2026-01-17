import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia

listener = sr.Recognizer()
machine = pyttsx3.init()

def talk(text):
    machine.say(text)
    machine.runAndWait()

def input_instruction():
    try:
        with sr.Microphone() as origin:
           print("listening...")
           voice = listener.listen(origin)
           instruction = listener.recognize_google(voice)

           if "shashitha" in instruction:
                instruction = instruction.replace('shashitha', "")
                print("Command:", instruction)
           return(instruction) 

    except:
        return ""

def play_shashitha():
    instruction = input_instruction()
    print("You said:", instruction)

    if "play" in instruction:
        song = instruction.replace('play', "")
        talk("playing" + song)
        pywhatkit.playonyt(song)

    elif "time" in instruction:
        time = datetime.datetime.now().strftime('%I:%M%p')
        talk("current time is "+ time)

    elif "date" in instruction:
        date = datetime.datetime.now().strftime('%d /%m /%Y')  
        talk("Today's date " + date)

    elif "how are you" in instruction:
        talk("I am fine, How about you")

    elif "what is your name" in instruction:
        talk("I an shashitha, What can I do for you?")

    elif "who is" in instruction:
        person = instruction.replace('who is', "")
        info = wikipedia.summary(person, 1)
        print(info)
        talk(info)

    elif instruction == "":
        talk("I did not hear you")
    
    else: 
        talk("Please repeat")
        
play_shashitha()
