from Script import*
from RGame.Physics import*
from RGame.MainScr import*;
from RGame.SDL import*;
from RGame.GFX import*
from RGame.Script import*


class MainScript(RG_MainScript):
    
    def Main(self):
        self.MainWindow.WindowBackGround = "White";
        self.MyBalls:list[ScriptTest] = []
        for x in range(0,50):
            vel = RG_Velocity2D( RandomFloat(-3,3), RandomFloat(-3,3));
            pos = RG_Position2D(self.MainWindow.WindowWidth/2-25, self.MainWindow.WindowHeight/2-25)
            radius = RandomInt(10,30);
            if(x % 2 == 0): color = "Orange" 
            else: color = "Blue" 
            self.MyBalls.append(ScriptTest(self,pos,vel, RG_App_Circle(self.MainWindow.Screen,radius,color,RG_Vector2D(radius,radius)),str(x)));
        for ball in self.MyBalls:
            ball.Appearance.Render()
            pass
        pass;
    
    def PhysicsTick(self, deltatime):
        # Put simulation stuff here
        pass;
    
    def Render(self):
        # Put GFX stuff here
        pass;
    
    pass;