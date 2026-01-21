from Automation.Automation_brain import Auto_main_brain,clear_file
from Automation.Battery import battery_Alert
from Tushar_Package_STT import listen
import threading
from Text_to_Speech import Fast_DeepFake_TTS



def check_inputs():
    output_text = ""
    while True: 
        # clear_file()
        with open("input.text", "r") as file:
            input_text = file.read().lower()
        if input_text != output_text:
            output_text = input_text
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

