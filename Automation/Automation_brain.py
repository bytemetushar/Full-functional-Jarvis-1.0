from Automation.web_open import openWeb
from Automation.open_Apps import open_App
import pyautogui as gui
from time import sleep
from Automation.Play_Music_SPFY import play_music_one_spotify
from Automation.Play_Music_YT import play_Music_YT
from Text_to_Speech import Fast_DeepFake_TTS
from Automation.Battery import get_battery_status
from Automation.Tab_Automation import handle_browser_action
from Automation.youtube_playback import perform_media_action

def close():
    gui.hotkey("alt", "f4")

def Search(text):
    gui.press("/")
    sleep(0.3)
    gui.write(text)
    sleep(0.4)
    gui.press("enter")


def clear_file():
    with open("input.text", "w") as file:
        file.truncate(0)

def Open_brain(text):
    if "website" in text or "web" in text or "open website named" in text:
        text = text.replace("open", "").strip()
        text = text.replace("web", "").strip()
        text = text.replace("website", "").strip()
        text = text.replace("open website named", "").strip()
        openWeb(text)
    else:
        text = text.replace("open", "").strip()
        text = text.replace("app", "").strip()
        open_App(text)


def Auto_main_brain(text):
    if text.startswith("open"):
        Open_brain(text)
    elif "close" in text:
        close()
    elif "spotify" not in text and ("play music" in text or "play song" in text or "play music on youtube" in text):
        Fast_DeepFake_TTS.speak("Which song do you wanna pplay?")
        clear_file()
        output_text = ""
        while True:
            with open("input.text", "r") as file:
                input_text = file.read().lower()
            if input_text != output_text:
                output_text = input_text
                play_Music_YT(output_text)
                break
    elif "spotify" in text or "play some music" in text or "play some song" in text or "play music on spotify" in text:
        Fast_DeepFake_TTS.speak("Which song do you wanna play?")
        sleep(3)
        clear_file()
        output_text = ""
        while True:
            with open("input.text", "r") as file:
                input_text = file.read().lower()
            if input_text != output_text:
                output_text = input_text
                play_music_one_spotify(output_text)
                break
    elif "exit" in text or "quit" in text or "terminate" in text:
        Fast_DeepFake_TTS.speak("Exiting now sir. Have a nice day!")
        exit()
    elif "battery status" in text or "battery kitni hai" in text:
        get_battery_status()
    elif text.startswith("search"):
        text = text.replace("search","")
        text = text.strip()
        Search(text)
    else:
        handle_browser_action(text)
        perform_media_action(text)