import pyautogui
from Text_to_Speech import Fast_DeepFake_TTS

def play_pause():
    pyautogui.press("space")

def stop_video():
    pyautogui.press("k")

def move_to_next_video():
    pyautogui.hotkey("shift", "n")

def move_to_previous_video():
    pyautogui.hotkey("shift", "p")

def forward_5s():
    pyautogui.press("right")

def backward_5s():
    pyautogui.press("left")

def forward_10s():
    pyautogui.press("l")

def backward_10s():
    pyautogui.press("j")

def go_to_start():
    pyautogui.press("home")

def go_to_end():
    pyautogui.press("end")

def jump_to_percent(n):  # 0–9
    pyautogui.press(str(n))

def volume_up():
    pyautogui.press("up")

def volume_down():
    pyautogui.press("down")

def mute_unmute():
    pyautogui.press("m")

def speed_up():
    pyautogui.hotkey("shift", ".")

def slow_down():
    pyautogui.hotkey("shift", ",")

def fullscreen():
    pyautogui.press("f")

def exit_fullscreen():
    pyautogui.press("esc")

def theater_mode():
    pyautogui.press("t")

def mini_player():
    pyautogui.press("i")

def toggle_captions():
    pyautogui.press("c")

def like_video():
    pyautogui.press("l")

def dislike_video():
    pyautogui.press("d")

def focus_search():
    pyautogui.press("/")

def scroll_down():
    pyautogui.scroll(-500)

def scroll_up():
    pyautogui.scroll(500)

def perform_media_action(text):
    try:
        if "next video" in text or "agla video" in text:
            move_to_next_video()
        elif "previous video" in text or "pichla video" in text:
            move_to_previous_video()
        elif "forward 5 second" in text:
            forward_5s()
        elif "backward 5 second" in text:
            backward_5s()
        elif "forward 10 second" in text:
            forward_10s()
        elif "backward 10 second" in text:
            backward_10s()
        elif "start" in text:
            go_to_start()
        elif "end" in text:
            go_to_end()
        elif "fullscreen" in text or "full screen" in text or "full screen kro" in text:
            fullscreen()
        elif "exit fullscreen" in text:
            exit_fullscreen()
        elif "theater" in text:
            theater_mode()
        elif "mini player" in text:
            mini_player()
        elif "mute" in text or "unmute" in text:
            mute_unmute()
        elif "volume up" in text:
            volume_up()
        elif "volume down" in text:
            volume_down()
        elif "speed up" in text:
            speed_up()
        elif "slow down" in text:
            slow_down()
        elif "captions" in text or "subtitle" in text:
            toggle_captions()
        elif "like" in text:
            like_video()
        elif "dislike" in text:
            dislike_video()
        elif "search" in text:
            focus_search()
        else:
            pass
    except Exception as e:
        Fast_DeepFake_TTS.speak("Some thing is wrong sir")