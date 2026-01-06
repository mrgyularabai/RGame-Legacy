#Accessing RGame.
from RGame.MainWindow import RG_MainWindow;
from RGame.Math import*;
from RGame.Sprites import*;
from RGame.Script import*;
from BallS import*;
import RGame.SDL as SDL;



#The script that will be run.
class MainScript:
    
    # Where the program starts.
    def Main(self, MainWindow:RG_MainWindow):
        MainWindow.WindowBackGround = "white";
        SDL.CreateLabel(self,text="hi", fontSize=42, fontType = "calibry")
        pass;
    
    # What runs every time the app moves forward a step.
    def PhysicsTick(self, deltaTime):
        pass;
    
    # What happens when everything gets put on the screen.
    def Render(self):
        
        pass;
    
    pass;
