@@ -0,0 +1,54 @@
import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
# Initialize the engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speech speed
# Speak function
def talk(text):
    engine.say(text)
    engine.runAndWait()
# Listen to user
def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙 Listening...")
        voice = listener.listen(source)
    try:
        command = listener.recognize_google(voice)
        command = command.lower()
        print(f"🗣 You said: {command}")
    except:
        talk("Sorry, I didn't get that.")
        return ""
    return command
# Main assistant logic
def run_assistant():
    command = take_command()
    if "play" in command:
        song = command.replace('play', '')
        talk(f"Playing {song}")
        pywhatkit.playonyt(song)
    elif "time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"The time is {time}")
    elif "who is" in command or "what is" in command:
        person = command.replace("who is", "").replace("what is", "")
        info = wikipedia.summary(person, sentences=2)
        print(info)
        talk(info)
    elif "joke" in command:
        joke = pyjokes.get_joke()
        print(joke)
        talk(joke)
    elif "exit" in command or "stop" in command:
        talk("Goodbye! Have a great day.")
        exit()
    else:
        talk("Please say the command again.")
# Run in loop
while True:
    run_assistant()