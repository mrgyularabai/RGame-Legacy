#Accessing RGame.
from RGame.MainWindow import RG_MainWindow;
from RGame.Math import*;
from RGame.Sprites import*;
from RGame.Script import*
import RGame.SDL as SDL;


#The script that will be run.
class MainScript:
    
    # Where the program starts.
    def Main(self, MainWindow:RG_MainWindow):
        MainWindow.WindowBackGround = "Gray";
        self.Script = SDL.CreateBall(velocity=RG_Velocity(1,1));
        pass;
    
    # What runs every time the app moves forward a step.
    def PhysicsTick(self, deltaTime):
        self.Script.Sprite.Bounce();
        pass;
    
    # What happens when everything gets put on the screen.
    def Render(self):
        pass;
    
    pass;
