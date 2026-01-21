import random
import threading
from check_internet import is_online
from Alert import Alert
from Text_to_Speech import Fast_DeepFake_TTS
from Data.Dailogs import Offline_dlg,Online_dlg
from co_brain import Jarvis


ran_online_dlg = random.choice(Online_dlg)
ran_offline_dlg = random.choice(Offline_dlg)


def main():
    if is_online():
        t1 = threading.Thread(target=Fast_DeepFake_TTS.speak, args=(ran_online_dlg,))
        t2 = threading.Thread(target=Alert, args=(ran_online_dlg,))
        t1.start()
        t2.start() 
        t1.join()
        t2.join()
        Jarvis()
    else:
        Alert(ran_offline_dlg)


main()