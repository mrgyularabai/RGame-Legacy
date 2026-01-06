#Accessing RGame.
from RGame.MainWindow import RG_MainWindow;
from RGame.Math import*;
from RGame.Sprites import*;
from RGame.Script import*
import RGame.SDL as SDL;
import random
import time


#The script that will be run.
class BallS(RG_Script):
    
    def Start(self, MainScript, MainWindow:RG_MainWindow):
        self.Drag = MainScript.Drag;
        self.count = 0;
        pass;
    
    def PhysicsTick(self, deltaTime):
        speed = self.Sprite.Velocity.GetSpeed();
        if(self.Sprite.Bounce()):
            speed += 0.3;
        if(speed < self.Drag*deltaTime): 
            self.Sprite.Velocity *= 0;
            self.Sprite.Appearance.Deactivate();
        else: 
            newSpeed = speed - (self.Drag*deltaTime)
            self.Sprite.Velocity.SetSpeed(newSpeed);
        pass;
    
    def Render(self):
        if(self.Sprite.Appearance.Activate):return;
        self.count += 1;
        if(self.count == 2):
            self.Deacivate()
            
        pass;
    
    pass;
