#pip install psutil
import psutil
import time
from Alert import Alert
from Text_to_Speech import Fast_DeepFake_TTS
import threading


battery = psutil.sensors_battery()

def battery_Alert():
    while True:
        time.sleep(3)
        percentage = int(battery.percent)
        if percentage == 100 and battery.power_plugged:
            t1 = threading.Thread(target=Alert,args=("100% Battery Charged. Please unplug the charger.",))
            t2 = threading.Thread(target=Fast_DeepFake_TTS.speak, args=("Sir, Battery is at 100 percent. Please unplug the charger.",))
            t2.start()
            t1.start()
            t2.join()
            t1.join()
        elif percentage <= 20 and not battery.power_plugged:
            Fast_DeepFake_TTS.speak("Sorry to diturbe you sir but Battery is low, Please plug in the charger.")
        time.sleep(10)





def check_plug():
    print("---started---")
    battery = psutil.sensors_battery()
    previous_state = battery.power_plugged
    while True:
        battery = psutil.sensors_battery()
        if battery.power_plugged != previous_state :
            if battery.power_plugged:
                t1 = threading.Thread(target=Alert,args=("Charging **STARTED**",))
                t2 = threading.Thread(target=Fast_DeepFake_TTS.speak, args=("Charging started",))
                t2.start()
                t1.start()
                t2.join()
                t1.join()
            else:
                t1 = threading.Thread(target=Alert,args=("Charging **STOPPED**",))
                t2 = threading.Thread(target=Fast_DeepFake_TTS.speak, args=("Charging STOPPED",))
                t2.start()
                t1.start()
                t2.join()
                t1.join()
            previous_state = battery.power_plugged



def get_battery_status():
    percentage = int(battery.percent)
    Fast_DeepFake_TTS.speak(f"Sir, Battery is at {percentage} percent.")