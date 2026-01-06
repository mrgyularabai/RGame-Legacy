#Accessing RGame.
from RGame.MainWindow import RG_MainWindow;
from RGame.Math import*;
from RGame.Sprites import*;
from RGame.Script import*
import RGame.SDL as SDL;
import random
import time


#The script that will be run.
class MainScript:
    
    # Where the program starts.
    def Main(self, MainWindow:RG_MainWindow):
        MainWindow.WindowBackGround = "cyan";
        self.MyBalls = []
        self.Drag = 0.001
        for x in range(0,1000):
            vel = RG_Velocity( Decimal( random.random() * 2-1), Decimal( random.random() * 2-1));
            pos = RG_Position(Decimal(MainWindow.WindowWidth/2)-25, Decimal(MainWindow.WindowHeight/2)-25)
            self.MyBalls.append(SDL.CreateBall(radius=25, position= pos, velocity=vel, color="blue",name=x));
            random.seed(time.perf_counter_ns()); 
        pass;
    
    # What runs every time the app moves forward a step.
    def PhysicsTick(self, deltaTime):
        for ball in self.MyBalls:
            ball.Sprite.Bounce();
            speed = ball.Sprite.Velocity.GetSpeed();
            if(speed < self.Drag*deltaTime): 
                ball.Sprite.Velocity *= 0;
                ball.Sprite.Appearance.Deactivate()
                self.MyBalls.remove(ball)
            else: 
                newSpeed = speed - (self.Drag*deltaTime)
                ball.Sprite.Velocity.SetSpeed(newSpeed);
            
        pass;
    
    # What happens when everything gets put on the screen.
    def Render(self):
        pass;
    
    pass;
