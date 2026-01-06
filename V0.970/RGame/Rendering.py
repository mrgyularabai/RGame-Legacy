from tkinter import*;
from .SDL.Reference import*;
import threading;
import time;
from multiprocessing import Process
from multiprocessing import cpu_count

class RG_RenderingManager:

    # Variables
    # window
    Window:Tk = None;
    Screen:Canvas = None;
    
    #Frame rate
    FrameRate:int = 30;
    _pause:float = 1/FrameRate;
    
    #Running
    BlockRender:bool = False;
    Run:bool = True
    FailedRenderCount:int = 0;
        
    Ended = False;
    

    # Constructor (Where it starts)
    def __init__(self, mainScript, window:Tk, frameRate:ref = ref(30), scripts:ref = ref([]), failedRenderFailsafe:ref = ref(10), width:int=600, height:int=400, backGround:ref = ref("Black")):
        
        print("Main\\Init\\MainWindow> Started  | creating -> Render");
        
        print("\nMain\\Init\\MainWindow\\Render> Started  | creating -> General Values");
        try:
            self._mainScript = mainScript;
            self.Window = window;
            self._renderList = scripts;
            self._width = width;
            self._height = height;
            self._backGround = backGround;
            self._failedRenderFailsafe = failedRenderFailsafe;
        except Exception as e:
            print("Failed initializing general input variables.\n\n");
            raise e;
        print("Main\\Init\\MainWindow\\Render> Finished | creating -> General Values");
        
        print("Main\\Init\\MainWindow\\Render> Started  | setting -> Frame Rate ");
        try:
            self.FrameRate = frameRate;
            self._oldFrameRate = self.FrameRate.Value;
            self._pause = int(1000/frameRate.Value);
        except Exception as e:
            print("Failed to initialize frame rate.\n\n");
            raise e;
        print("Main\\Init\\MainWindow\\Render> Finished | setting -> Frame Rate ");
        
        print("Main\\Init\\MainWindow\\Render> Started  | creating -> Canvas");
        try:
            self.Screen = Canvas(self.Window, width = width, height = height, bg = backGround);
        except Exception as e:
            print("Failed to create Canvas.\n\n");
            raise e;
        print("Main\\Init\\MainWindow\\Render> Finished | creating -> Canvas");
        
        print("Main\\Init\\MainWindow\\Render> Started  | printing -> Canvas");
        try:
            self.Screen.pack();
        except Exception as e:
            print("Failed to put Canvas on window.\n\n");
            raise e;
        print("Main\\Init\\MainWindow\\Render> Finished | printing -> Canvas");
        
        print("\nMain\\Init\\MainWindow> Finished | creating -> Render");
        pass;

    def StartRendering(self, width:int=600, height:int=400, backGround:ref = ref("Black")):
        
        print("Main\\Start up\\MainWindow> Started  | configuring -> Canvas");
        self.Screen.config(width = width, height = height, bg = backGround);
        print("Main\\Start up\\MainWindow> Finished | configuring -> Canvas");
        print("Main\\Start up\\MainWindow> Starting | Render");
        
        try:
            self.Window.after(1, self.StartRender);
            self.Window.protocol("WM_DELETE_WINDOW", self.End);
            self.Window.mainloop();
        except Exception as e:
            print("Failed to start the rendering.\n\n");
            raise e;

        pass;
    
    #Render
    def StartRender(self):
        print("Main\\Start up\\MainWindow> Started  | Render");
        print("\nMain\\Start up> Started  | MainWindow");
        print("\nMain> Finshed  | Start up\n\n");
        self.Render();
    
    def Render(self):
        
            
        while self.BlockRender:
            pass;
        
        while True:
            try:
                self.Screen.after(self._pause,self.DoRender);
                break;
            except Exception as e:
                
                print("Failed To appoint Render.\n\n");
                
                self.FailedRenderCount += 1;
                if(self.FailedRenderCount == self._failedRenderFailsafe.Value): 
                    print(f"\nFailed render attempt count went above fail safe limit.\nCurrent failsafe: {self._failedRenderFailsafe.Value}.\n")
                    raise e;
        
        pass;
    
    def DoRender(self):
        
        if(self._oldFrameRate != self.FrameRate.Value):
            self._oldFrameRate = self.FrameRate.Value;
            self._pause = int(1000/self.FrameRate.Value);
        
        try:
            p = Process(target=self.RendAsync);
            p.run();
            
        except Exception as e:
                            
            self.FailedRenderCount += 1;
            if(self.FailedRenderCount == self._failedRenderFailsafe.Value): 
                print(f"\nFailed render attempt count went above fail safe limit.\nCurrent failsafe: {self._failedRenderFailsafe.Value}.\n")
                raise e;
        
        self.Render();
        
        pass;
    
    def End(self):
        if(self.Ended) : return;
        print("\n\nMain> Started  | Ending .")
        print("Main\\Ending> Started  | ending -> rendering.")
        self.Run = False;
        self.Window.quit();
        print("Main\\Ending> Finished | closing -> rendering.")
        print("Main\\Ending> Started  | ending -> physics.")
        self._mainScript.MainPhysics.End();
    pass;

    def RendAsync(self):
        self._mainScript.Render();
        for Src in self._renderList.Value:
            Src.Render();
            pass;



