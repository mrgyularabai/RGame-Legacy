from .MAIN import MainWindow
from .Sprites import RG_Sprite;

class RG_Script:
    Sprite = RG_Sprite();
    def __init__(self, sprite:RG_Sprite, mainScript) -> None:
        self.Sprite = sprite;
        self.ScreenWidth = MainWindow.WindowWidth;
        self.ScreenHeight = MainWindow.WindowHeight;
        self.Start(mainScript,MainWindow);
        self.Activate();
        pass;
    
    def Start(self, MainScript, MainWindow):
        pass;
    
    def PhysicsTick(self, deltaTime):
        pass;
    
    def Render(self):
        pass;
    
    def Deacivate(self):
        MainWindow.ScriptRender.remove(self);
        MainWindow.ScriptTick.remove(self);
        MainWindow.SpriteList.remove(self.Sprite);
        pass;
    
    def Activate(self):
        MainWindow.ScriptRender.append(self);
        MainWindow.ScriptTick.append(self);
        MainWindow.SpriteList.append(self.Sprite);
        pass;
    
    pass