from Script import ScriptTest
from RGame.MainScr import RG_MainScript;
from RGame.SDL import*;
from RGame.GFX import*


class MainScript(RG_MainScript):
    
    def Main(self):
        self.MainWindow.WindowBackGround = "black";
        self.FrameRate.Value = 30;
        self.TickInterval = 0.025
        self.accellaration = 0.001;
        self.MaxSpeed = 1;
        self.MinSpeed = 0.05;
        self.accellaration = 0.1;
        self.MainWindow.Bind("Left",self.SpeedUp)
        self.MainWindow.Bind("Right",self.SpeedDown)
        self.MyBalls = []
        self.Drag = 0.05
        for x in range(0,100):
            vel = RG_Velocity2D( RandomFloat(-3,3), RandomFloat(-3,3));
            pos = RG_Position2D(self.MainWindow.WindowWidth/2, self.MainWindow.WindowHeight/2)
            self.MyBalls.append(ScriptTest(self,pos,vel, RG_App_Circle(self.MainWindow.Screen,20,"White", RG_Vector2D(20,20)),str(x)));
        pass;
    
    def SpeedUp(self,args):
        if(self.MaxSpeed == self.MainPhysics.Interval): return;
        self.MainPhysics.Interval += self.accellaration;
        if(self.MaxSpeed < self.MainPhysics.Interval): self.MainPhysics.Interval = self.MaxSpeed;
        pass;
    
    def SpeedDown(self,args):
        if(self.MinSpeed == self.MainPhysics.Interval): return;
        self.MainPhysics.Interval -= self.accellaration;
        if(self.MinSpeed > self.MainPhysics.Interval): self.MainPhysics.Interval = self.MinSpeed;
        pass;
    
    def PhysicsTick(self, deltatime):
        pass
    
    pass;
