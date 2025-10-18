import speech_recognition as sr
import requests
import pyttsx3

# Text-to-Speech setup
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("  Listening... (say: status / time / help / exit)")
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print(f"  You said: {command}")
        return command
    except sr.UnknownValueError:
        print(" Couldn't understand you.")
        return None
    except sr.RequestError:
        print(" Speech service error.")
        return None

def send_to_mcp(command):
    url = f"http://127.0.0.1:8000/command/{command}"
    try:
        res = requests.get(url, timeout=5)
        data = res.json().get("MCP_Response", {})
        result = data.get("result", "No response.")
        print("MCP:", result)
        speak(result)
    except Exception as e:
        print(" Error talking to MCP:", e)

if __name__ == "__main__":
    print("Voice interface ready. Say 'exit' to quit.")
    while True:
        cmd = listen()
        if not cmd:
            continue
        if "exit" in cmd.lower() or "quit" in cmd.lower():
            speak("Goodbye, Commander.")
            break
        send_to_mcp(cmd)
