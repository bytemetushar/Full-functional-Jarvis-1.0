import pyautogui
import time
from Text_to_Speech import Fast_DeepFake_TTS

pyautogui.FAILSAFE = True

def zoom_in():
    pyautogui.hotkey("ctrl", "+")

def zoom_out():
    pyautogui.hotkey("ctrl", "-")

def zoom_reset():
    pyautogui.hotkey("ctrl", "0")

def minimize_window():
    pyautogui.hotkey("win", "down")

def maximize_window():
    pyautogui.hotkey("win", "up")

def close_window():
    pyautogui.hotkey("alt", "f4")

def switch_window():
    pyautogui.hotkey("alt", "tab")

def copy():
    pyautogui.hotkey("ctrl", "c")

def paste():
    pyautogui.hotkey("ctrl", "v")

def cut():
    pyautogui.hotkey("ctrl", "x")

def undo():
    pyautogui.hotkey("ctrl", "z")

def redo():
    pyautogui.hotkey("ctrl", "y")

def select_all():
    pyautogui.hotkey("ctrl", "a")

def save():
    pyautogui.hotkey("ctrl", "s")


def type_text(text, delay=0.05):
    pyautogui.write(text, interval=delay)

def press_enter():
    pyautogui.press("enter")

def press_escape():
    pyautogui.press("esc")

def press_tab():
    pyautogui.press("tab")


def left_click():
    pyautogui.click()

def right_click():
    pyautogui.rightClick()

def double_click():
    pyautogui.doubleClick()

def new_tab():
    pyautogui.hotkey("ctrl", "t")

def close_tab():
    pyautogui.hotkey("ctrl", "w")

def refresh_page():
    pyautogui.press("f5")

def open_incognito():
    pyautogui.hotkey("ctrl", "shift", "n")

def volume_up():
    pyautogui.press("volumeup")

def volume_down():
    pyautogui.press("volumedown")

def mute_volume():
    pyautogui.press("volumemute")

def play_pause():
    pyautogui.press("playpause")

def next_track():
    pyautogui.press("nexttrack")

def previous_track():
    pyautogui.press("prevtrack")

def open_run():
    pyautogui.hotkey("win", "r")

def open_task_manager():
    pyautogui.hotkey("ctrl", "shift", "esc")

def lock_screen():
    pyautogui.hotkey("win", "l")



def basic_commands(text):

    try:    
        if "zoom in" in text or "screen badi karo" in text or "zoom badhao" in text:
            zoom_in()

        elif "zoom out" in text or "screen choti karo" in text or "zoom kam karo" in text:
            zoom_out()

        elif "reset zoom" in text or "normal zoom" in text:
            zoom_reset()

        elif "minimize" in text or "window chhoti" in text:
            minimize_window()

        elif "maximize" in text or "full screen" in text:
            maximize_window()

        elif "close window" in text or "window band karo" in text:
            close_window()

        elif "copy" in text or "copy karo" in text:
            copy()

        elif "paste" in text or "paste karo" in text:
            paste()

        elif "cut" in text or "cut karo" in text:
            cut()

        elif "undo" in text:
            undo()

        elif "redo" in text:
            redo()

        elif "select all" in text:
            select_all()

        elif "save file" in text or "save karo" in text:
            save()

        elif "press enter" in text:
            press_enter()

        elif "escape" in text or "back jao" in text:
            press_escape()

        elif "tab" in text:
            press_tab()

        elif "left click" in text:
            left_click()

        elif "right click" in text:
            right_click()

        elif "double click" in text:
            double_click()

        elif "refresh" in text or "reload" in text:
            refresh_page()

        elif "incognito" in text:
            open_incognito()

        elif "volume up" in text or "awaaz badhao" in text:
            volume_up()

        elif "volume down" in text or "awaaz kam karo" in text:
            volume_down()

        elif "mute" in text:
            mute_volume()
            
        elif "next song" in text:
            next_track()

        elif "previous song" in text:
            previous_track()

        elif "run command" in text:
            open_run()

        elif "task manager" in text:
            open_task_manager()

        elif "lock screen" in text:
            lock_screen()

        else:
            pass
    except Exception as e:
        Fast_DeepFake_TTS.speak("Something wrong sir")
   

