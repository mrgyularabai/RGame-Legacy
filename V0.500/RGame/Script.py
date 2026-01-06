from .MAIN import MainWindow
from .Sprites import RG_Sprite;

class RG_Script:
    Sprite = RG_Sprite();
    def __init__(self, sprite:RG_Sprite) -> None:
        self.Sprite = sprite;
        pass;
    
    def Start(self):
        pass;
    
    def PhysicsTick(self, DeltaTime):
        pass;
    
    def Render(self):
        pass;
    
    def Activate(self):
        self.Start();
        self.ScreenWidth = MainWindow.WindowWidth;
        self.ScreenHeight = MainWindow.WindowHeight;
        MainWindow.ScriptRender.append(self);
        MainWindow.ScriptTick.append(self);
        MainWindow.SpriteList.append(self.Sprite);
        pass;
    pass