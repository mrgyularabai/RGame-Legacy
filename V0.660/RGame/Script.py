from .MAIN import MainWindow as manwin
from .Sprites import RG_Sprite;

class RG_Script:
    Sprite = RG_Sprite();
    def __init__(self, sprite:RG_Sprite, mainScript) -> None:
        self.Sprite = sprite;
        self.Activate();
        self.mainScr = mainScript
        pass;
    
    def Start(self, MainScript, MainWindow):
        pass;
    
    def PhysicsTick(self, deltaTime):
        pass;
    
    def Render(self):
        pass;
    
    def Deactivate(self):
        manwin.ScriptRender.remove(self);
        manwin.ScriptTick.remove(self);
        manwin.SpriteList.remove(self.Sprite);
        pass;
    
    def Activate(self):
        manwin.ScriptRender.append(self);
        manwin.ScriptTick.append(self);
        manwin.SpriteRender.append(self.Sprite);
        manwin.SpriteTick.append(self.Sprite);
        pass;
    
    def afterMainInit(self,MainWindow):
        self.ScreenWidth = MainWindow.WindowWidth;
        self.ScreenHeight = MainWindow.WindowHeight;
        self.SetPhysicsSpeed = MainWindow.PhysicsManager.SetSpeed;
        self.Start(self.mainScr, MainWindow);
        pass;
    
    pass