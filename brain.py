import pyttsx3
import datetime
import webbrowser
import speech_recognition as sr
from urllib.parse import quote
from api_handler import weather_api_request
from personality import adjust_personality, sarcastic_filter, honesty_filter
from llm_brain import ai_response
from config import SPOTIFY_PLAYLIST_URL, LATITUDE, LONGITUDE

def speak(text):
    engine = pyttsx3.init('sapi5')
    engine.setProperty('rate', 190)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id) 
    
    engine.say(text)
    engine.runAndWait()
    engine.stop()  

# --- Greeting and Initialization ---
print("Testing T.A.R.S Voice Protocol...")
speak("Testing TARS Voice Protocol. System initialized. Ready for commands.")    

# --- Speech Recognition Initialization ---
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        # r.adjust_for_ambient_noise(source, duration=1)
        r.energy_threshold = 300
        print("\nListening...")
        r.pause_threshold = 1
        audio = r.listen(source)

        try:
            # audio = r.listen(source, timeout=5, phrase_time_limit=10)
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
        except Exception as e:
            # print("Sorry, I didn't catch that. Please try again.")
            return ""
        
        return query.lower()
    

def run_personality_adjustment():
    speak("Please provide the new humor setting (0-100):")
    humor_input = take_command()
    print(f"DEBUG: Humor input received: {humor_input}")
    
    speak("Please provide the new honesty setting (0-100):")
    honesty_input = take_command()
    print(f"DEBUG: Honesty input received: {honesty_input}")

    try:
        humor = int(humor_input)
        honesty = int(honesty_input)
        adjust_personality(humor, honesty)
        speak(f"Personality settings adjusted: Humor = {humor}%, Honesty = {honesty}%")
    except ValueError:
        speak("Invalid input. Please provide numeric values for humor and honesty settings between 0 to 100.")


def tars_respond(content):
    # Apply honesty filter
    response = honesty_filter(content)
    
    # Apply sarcasm filter
    sarcasm = sarcastic_filter()
    
    # Only print sarcasm if it's not empty
    if sarcasm:
        final_message = f"{response} ... {sarcasm}"
    else:
        final_message = f"{response}"

    print(f"T.A.R.S.: {final_message}")
    # voice_message = final_message.replace("T.A.R.S.", "TARS")
    speak(final_message)


# --- Main Interaction Loop ---
if __name__ == "__main__":
  speak("Hello, I am TARS. How can I assist you today?")

  while True:    
    
    user_input = take_command()
    
    if "search" in user_input:
        query = user_input.replace("search", "").strip()
        speak(f"Searching for {query}")
        encoded_query = quote(query)
        webbrowser.open(f"https://www.google.com/search?q={encoded_query}")

    elif "open youtube" in user_input:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "solve" in user_input:
        query = user_input.replace("solve", "").strip()
        speak(f"Looking up how to solve {query}")
        encoded_query = quote(query)
        webbrowser.open(f"https://www.google.com/search?q={encoded_query}+solution")

    elif "play my playlist" in user_input:
        speak("Opening your Spotify playlist.")
        webbrowser.open(SPOTIFY_PLAYLIST_URL)

    elif "hello" in user_input:
        speak("Hello, what is up?")

    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")

    elif "date" in user_input:
        current_date = datetime.datetime.now().strftime("%d of %B , %Y")
        speak(f"Today's date is {current_date}")  

    elif "weather" in user_input:
        temp = weather_api_request(LATITUDE, LONGITUDE) # Coordinates for Location
        if temp is not None:
            # speak(f"The current temperature in Thane is {temp} degrees Celsius.") 
            response = f"The current temperature in Thane is {temp} degrees Celsius."
            tars_respond(response)
        else:
            # speak("Sorry, I couldn't fetch the weather data at the moment.")     
            response = "Sorry, I couldn't fetch the weather data at the moment."
            tars_respond(response)

    elif "adjust personality" in user_input:
        run_personality_adjustment() 
           
    elif not user_input:
        print("DEBUG: No input detected. Continuing to listen...") 

    elif "exit" in user_input or "quit" in user_input or "good bye" in user_input or "end" in user_input:
        speak(" Goodbye! Have a great day! ")
        break

    else:
        print(f"Calling AI for: {user_input}")
        response = ai_response(user_input)
        # tars_respond(response)
        print(f"T.A.R.S.: {response}")
        voice_message = response.replace("T.A.R.S.", "TARS")
        speak(voice_message)

   
 