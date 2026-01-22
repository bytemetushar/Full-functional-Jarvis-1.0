from Automation.Automation_brain import Auto_main_brain,clear_file
from Tushar_Package_STT import listen
import threading
from Text_to_Speech.wake_word import has_wake_word, remove_wake_word

def check_inputs():
    output_text = ""
    while True:
        with open("input.text", "r") as file:
            input_text = file.read().lower()
            if not has_wake_word(input_text):
                continue
            input_text_1 = remove_wake_word(input_text)
        if input_text_1 != output_text:
            output_text = input_text_1
            if output_text:
                Auto_main_brain(output_text)
        else:
            pass
            

def Jarvis():
    clear_file()
    t1 = threading.Thread(target=listen)
    t2 = threading.Thread(target=check_inputs)
    t1.start()
    t2.start()
    t1.join()
    t2.join()

