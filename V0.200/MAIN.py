from tkinter import*;
import threading;
from Rendering import *;

class Main:

    window = None;

    def __init__(self):
        GUI = threading.Thread(target=self.Start)
        GUI.start()
        pass;
    
    def Start(name):
        window = Tk(screenName="Animation");
        try:
            RenderMan = RenderingManager(window)
        except:
            print("Failed to Start rendering.")
        mainloop();
        input()
        pass;
    
    pass;
