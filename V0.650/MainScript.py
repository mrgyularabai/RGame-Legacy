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
        MainWindow.WindowBackGround = "black";
        self.MyBalls = []
        self.Drag = 0.01
        for x in range(0,1000):
            vel = RG_Velocity( SDL.RandomFloat(-3,3), SDL.RandomFloat(-3,3));
            pos = RG_Position(MainWindow.WindowWidth/2-25, MainWindow.WindowHeight/2-25)
            ball = SDL.CreateSpriteBall(radius=20, position= pos, velocity=vel, color="white",name=x)
            BallS(sprite=ball,mainScript=self);
        pass;
    
    # What runs every time the app moves forward a step.
    def PhysicsTick(self, deltaTime):
            
        pass;
    
    # What happens when everything gets put on the screen.
    def Render(self):
        pass;
    
    pass;
