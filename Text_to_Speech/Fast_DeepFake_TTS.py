import os
import subprocess
import tempfile
from playsound import playsound #version ==1.2.2
import threading

#en-IN-NeerjaNeural   en-IN-PrabhatNeural en-CA-LiamNeural
def speak(text:str, voice: str='en-CA-LiamNeural') -> None:
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp_file:
            output_path = temp_file.name
        command = f'edge-tts --voice {voice} --text "{text}" --write-media {output_path}'
        subprocess.run(command,shell=True, check=True)

        threading.Thread(target=playsound, args=(output_path,)).start()

    except Exception as e:
        print("Error in speak function:", e)


# speak("Hello, i am Jarvis")
