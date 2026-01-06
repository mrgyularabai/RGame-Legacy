from tkinter import*;
from .Rendering import*;
from .Physics import*;

class RG_MainWindow:
    WindowTitle:str = "RGame";
    WindowHeight = 500;
    WindowWidth = 800;
    WindowBackGround = "White";
    WindowIcon = "RGame\\RGameIcon.ico"
    PixelPerSecond = False;
    FrameRate:int = 30;
    FailedRenderFailsafe:int = 10;
    PhysicsTimeInterval:int = 10;
    PhysicsTickFailsafe:int = 10;
    RenderingManager:RG_RenderingManager = None;
    PhysicsManager:RG_PhysicsManager = None;
    BGColor = "";
    SpriteRender:list = []
    SpriteTick:list = []
    ScriptRender:list = []
    ScriptTick:list = []
    Activate:bool = True;
    
    def __init__(self, MainScr):
        if(MainScr == None) : return;
        self.MainScript = MainScr;
    
    def Start(self):
        if(not self.Activate):
            input();
            return;
        self.CreateWindow()
        try:
            self.PhysicsManager = RG_PhysicsManager(self.MainScript, self.ScriptTick, self.SpriteRender, self.PhysicsTimeInterval, self.PhysicsTickFailsafe, pixelsPerSecond = self.PixelPerSecond);
            self.SetPhysicsSpeed = self.PhysicsManager.SetSpeed;
        except Exception as e:
            print("Failed to initialize PhysicsManager.\n\n")
            raise e;
        
        try:
            self.RenderingManager = RG_RenderingManager(
                self.MainScript, self.MainWindow, self.PhysicsManager.End, self.ScriptRender,
                self.FrameRate, self.SpriteRender, self.FailedRenderFailsafe,
                self.WindowWidth, self.WindowHeight, self.WindowBackGround
                );
        except Exception as e:
            print("Failed to initialize RenderingManager.\n\n")
            raise e;
        
        self.PhysicsManager.StartPhysics();
        for p in self.ScriptTick:
            p.afterMainInit(self)
        self.RenderingManager.StartRendering();
        while not self.PhysicsManager.Ended:
            pass;
        input("\nEnded(Press enter to close): ");
        pass;
    
        pass;
    def CreateWindow(self):
        self.MainWindow = Tk(self.WindowTitle);
        self.MainWindow.title(self.WindowTitle);
        #photo = PhotoImage(file = self.WindowIcon);
        #self.MainWindow.iconphoto(False, photo);
        self.MainWindow.iconbitmap(self.WindowIcon);
        self.MainWindow.maxsize(self.WindowWidth,self.WindowHeight);
        self.MainWindow.minsize(self.WindowWidth,self.WindowHeight);
        pass;
    