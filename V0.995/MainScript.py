from Script import*
from RGame.Physics import*
from RGame.MainScr import*;
from RGame.SDL import*;
from RGame.GFX import*
from RGame.Script import*


class MainScript(RG_MainScript):
    
    def Main(self):
        self.ball = RG_Circle(self,RG_Position2D(25,25),RG_Velocity2D(3,3),OffSet=RG_Vector2D(0,0))
        pass;
    
    
    def PhysicsTick(self, deltatime):
        self.ball.Bounce()
        pass
    
    pass;
