from playsound import playsound
import os
sound = os.path.join(os.path.dirname(__file__) , "sounds" , "success.mp3")

playsound(sound)
print("Sound played")