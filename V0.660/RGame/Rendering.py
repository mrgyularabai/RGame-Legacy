from tkinter import*;
import threading;
import time;

class RG_RenderingManager:

    # Variables
    # window
    Window:Tk = None;
    Screen:Canvas = None;
    
    #Frame rate
    FrameRate:float = 30;
    _pause:float = 1/FrameRate;
    
    #Running
    BlockRender:bool = False;
    Run:bool = True
    FailedRenderCount:int = 0;
    FailedRenderFailsafe:int = 10;
    
    #ToDo list
    RenderList:list = [];
    Scripts:list = [];
    
    Ended = False;
    

    # Constructor (Where it starts)
    def __init__(self, mainScrCaller, window:Tk, windowCanceledCallback, scripts:list = [], frameRate = 30, renderList:list = [], failedRenderFailsafe:int = 10, width:int=600, height:int=400, BackGround:str = "Black"):
        
        print("Started initialization of rendering.")
        
        try:
            self.RenderList = renderList;
            self.CanceledCallback = windowCanceledCallback;
            self.Window = window;
            self.FailedRenderFailsafe = failedRenderFailsafe;
            self.MainScriptCaller = mainScrCaller;
            self.Scripts = scripts;
        except Exception as e:
            print("Failed initializing general input variables.\n\n");
            raise e;
        
        try:
            self.FrameRate = frameRate;
            self._pause = int(1000/frameRate);
        except Exception as e:
            print("Failed to initialize frame rate.\n\n");
            raise e;
        
        try:
            self.Screen = Canvas(self.Window, width = width, height = height, bg = BackGround);
        except Exception as e:
            print("Failed to create Canvas.\n\n");
            raise e;
        
        try:
            self.Screen.pack();
        except Exception as e:
            print("Failed to put Canvas on window.\n\n");
            raise e;
        
        print("Successfully initialized rendering.\n\n")
        
        pass;

    def StartRendering(self):
        
        print("Starting rendering.");
        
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
        print("Successfully started rendering.");
        self.Render();
    
    def Render(self):
        
            
        while self.BlockRender:
            pass;
        
        while True:
                
            try:
                if(self.Run) : self.Screen.after(self._pause,self.DoRender),
                break;
            except Exception as e:
                
                print("Failed To appoint Render.\n\n");
                
                self.FailedRenderCount += 1;
                if(self.FailedRenderCount == self.FailedRenderFailsafe): 
                    print(f"\nFailed render attempt count went above fail safe limit.\nCurrent failsafe: {self.FailedRenderFailsafe}.\n")
                    raise e;
        
        pass;
    
    def DoRender(self):
        self.BlockRender = True;
        
        try:
            self.MainScriptCaller.Render();
            
            for Src in self.Scripts:
                Src.Render();
                pass;
            
            
            for Obj in self.RenderList:
                
        
                Obj.Render(self.Screen);
                pass;
            
        except Exception as e:
                            
            self.FailedRenderCount += 1;
            if(self.FailedRenderCount == self.FailedRenderFailsafe): 
                print(f"\nFailed render attempt count went above fail safe limit.\nCurrent failsafe: {self.FailedRenderFailsafe}.\n")
                raise e;
        
        self.BlockRender = False;
        self.Render();
        
        pass;
    
    def End(self):
        if(self.Ended) : return;
        print("\n\nEnding Render.")
        self.Run = False;
        self.Ended = True;
        self.CanceledCallback();
        self.Window.quit();
        print("Rendering successfully ended.")
    pass;


