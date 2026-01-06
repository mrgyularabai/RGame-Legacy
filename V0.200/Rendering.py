from tkinter import*;
from RenderingObjects import*;
import threading;
import time;

class RenderingManager:

    # Variables
    screen = "";
    renderObjectList = [];
    LastRend = 1;
    rendering = False;
    
    B = 0
    G = 0

    # Constructor (Where it starts)
    def __init__(self, window):

        print("Rendering starting.");

        try:
            self.screen = Canvas(window, width=600, height=400)
        except:
            print("Failed to create Canvas.");
            pass;

        try:
            self.screen.pack();
        except:
            print("Failed to put Canvas on window.");
            pass;

        try:
            b = Ball(self.screen.create_oval(20,20,70,70,fill="Black"));
            b.Velocity.X = 0.1;
            b2 = Ball(self.screen.create_oval(20,20,70,70,fill="Green"));
            b2.Velocity.X = 0.1
            self.renderObjectList.append(b);
            self.renderObjectList.append(b2);
        except:
            print("Failed to fill Render Object list.");
            pass;

        try:
            StartRenderThread = threading.Thread(target=self.StartRender);
            StartRenderThread.name = "Rendering Thread";
            StartRenderThread.start();
        except:
            print("Fialed to start rendering.");
            pass;

        pass;
    
    #Render
    def StartRender(self):
        print("Successfuly started Rendering");
        self.Render();
        while True:
            self.Render()
            time.sleep(0.001)
            pass;
    
    def Render(self):
        self.screen.after(0,self.DoRender)
        pass;
    
    def DoRender(self):
        while self.rendering:
            pass;
        self.rendering=True;
        multiplyer=(time.perf_counter()-self.LastRend)*1000;
        for Obj in self.renderObjectList:
            self.RenderOne(Obj,multiplyer)
            pass;
        self.rendering=False;
        self.LastRend = time.perf_counter()
        pass;

    def RenderOne(self, RendObject, multiplyer):
        self.screen.moveto(RendObject.Shape, RendObject.Velocity.X*multiplyer, RendObject.Velocity.Y*multiplyer);
        pass;

