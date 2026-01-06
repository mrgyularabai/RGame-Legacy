#Accessing RGame.
from RGame.MainWindow import RG_MainWindow;
from RGame.Math import*;
from RGame.Sprites import*;
from RGame.Script import*
import RGame.SDL as SDL;
import time
import math


#The script that will be run.
class BallS(RG_Script):
    count = 0
    speed = 10;
    def Start(self, MainScript,MainWindow:RG_MainWindow):
        self.OffX = self.ScreenHeight / 2;
        self.OffY = self.ScreenHeight / 2;
        self.ScaleX = 100;
        self.ScaleY = 100;
        self.leng = 0;
        MainWindow.MainWindow.bind("<Left>", self.Increase)
        MainWindow.MainWindow.bind("<Right>", self.Decrease)
        pass;
    
    def PhysicsTick(self, deltaTime):
        self.leng += self.Sprite.Velocity.GetLength();
        self.Sprite.Position.X = math.sin(self.leng/self.ScaleX)*self.ScaleX+self.OffX;
        self.Sprite.Position.Y = math.cos(self.leng/self.ScaleY)*self.ScaleY+self.OffY;
        
        self.SetPhysicsSpeed(self.speed)
        pass;
    
    def Render(self):
        if(self.Sprite.Appearance.Activate):return;
        self.count += 1;
        if(self.count == 2):
            self.Deacivate()
        pass;
    
    def Decrease(self,args):
        if(self.speed == 0.1):
            return;
        self.speed -= 0.1;
        if(self.speed < 0.1):
            self.speed = 0.1;
            return;
        pass;
    
    
    def Increase(self,args):
        self.speed += 0.1;
        pass;
    
    pass;
