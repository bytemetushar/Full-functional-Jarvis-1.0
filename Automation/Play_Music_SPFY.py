import webbrowser
import time
import pyautogui as gui


# def focus_spotify_tab(max_tabs=10):
#     for _ in range(max_tabs):
#         screenshot = gui.screenshot()
#         if gui.locateOnScreen("spotify_logo.png", confidence=0.8):
#             return True
#         gui.hotkey("ctrl", "tab")
#         time.sleep(0.6)
#     return False


# def play_music_one_spotify(song_name):
#     gui.hotkey("alt", "tab")  # bring browser front
#     time.sleep(1)

#     found = focus_spotify_tab()

#     if not found:
#         webbrowser.open("https://open.spotify.com")
#         time.sleep(8)

#     gui.hotkey("ctrl", "k")
#     time.sleep(1)
#     gui.write(song_name)
#     time.sleep(3)
#     gui.leftClick(550, 600)



def play_music_one_spotify(song_name):
    webbrowser.open("https://open.spotify.com")
    time.sleep(15)
    gui.hotkey("ctrl","k")
    time.sleep(2)
    gui.write(song_name)
    time.sleep(5)
    gui.leftClick(550,600)

    