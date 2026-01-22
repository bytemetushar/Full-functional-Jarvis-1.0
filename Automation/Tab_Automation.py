import pyautogui
from Text_to_Speech import Fast_DeepFake_TTS


def go_back():
    pyautogui.hotkey("alt", "left")


def go_forward():
    pyautogui.hotkey("alt", "right")


def refresh_page():
    pyautogui.hotkey("ctrl", "r")


def hard_refresh():
    pyautogui.hotkey("ctrl", "shift", "r")


def new_tab():
    pyautogui.hotkey("ctrl", "t")


def close_tab():
    pyautogui.hotkey("ctrl", "w")


def reopen_last_tab():
    pyautogui.hotkey("ctrl", "shift", "t")


def next_tab():
    pyautogui.hotkey("ctrl", "tab")


def previous_tab():
    pyautogui.hotkey("ctrl", "shift", "tab")


def focus_address_bar():
    pyautogui.hotkey("ctrl", "l")


def close_window():
    pyautogui.hotkey("alt", "f4")


def minimize_window():
    pyautogui.hotkey("win", "down")


def maximize_window():
    pyautogui.hotkey("win", "up")


def switch_window():
    pyautogui.hotkey("alt", "tab")


def scroll_up():
    pyautogui.scroll(600)


def scroll_down():
    pyautogui.scroll(-600)


def play_pause_media():
    pyautogui.press("space")


def mute_tab():
    pyautogui.hotkey("ctrl", "m")


def handle_browser_action(text):
    try:
        if "go back" in text or "back jao" in text or "piche jao" in text:
            go_back()

        elif "go forward" in text or "aage jao" in text:
            go_forward()

        elif "refresh page" in text or "reload page" in text or "page refresh karo" in text:
            refresh_page()

        elif "hard refresh" in text or "force reload" in text:
            hard_refresh()

        elif "new tab" in text or "open new tab" in text or "new tab kholo" in text:
            new_tab()

        elif "close tab" in text or "tab band karo" in text:
            close_tab()

        elif "reopen tab" in text or "last tab wapas kholo" in text:    
            reopen_last_tab()

        elif "next tab" in text or "agli tab" in text:
            next_tab()

        elif "previous tab" in text or "pichli tab" in text:
            previous_tab()

        elif "address bar" in text or "url bar" in text or "search bar kholo" in text:
            focus_address_bar()

        elif "close window" in text or "window band karo" in text:
            close_window()

        elif "minimize window" in text or "window chhota karo" in text:
            minimize_window()

        elif "maximize window" in text or "window bada karo" in text:
            maximize_window()

        elif "switch window" in text or "window change karo" in text:
            switch_window()

        elif "scroll up" in text or "upar scroll karo" in text:
            scroll_up()

        elif "scroll down" in text or "niche scroll karo" in text:
            scroll_down()
            
        elif "mute tab" in text or "tab mute karo" in text:
            mute_tab()

        else:
            pass
    except Exception as e:
        Fast_DeepFake_TTS.speak("Some thing is wrong sir")
