from RGame.Script import RG_Script;
from RGame.SDL import*
from RGame.GFX import*

class ScriptTest(RG_Script):
    
    def Start(self):
        self.Drag = self.MainScript.Drag;
        self.count = 0;
        pass;
    
    def PhysicsTick(self, deltaTime):
        speed = self.Velocity.GetSpeed();
        if(speed == 0):
            self.__del__();
            return;
        if(self.Bounce()):
            speed += 0.3;
        if((speed-self.Drag*deltaTime) < (self.Drag*deltaTime)): 
            self.__del__();
            return;
        else: 
            newSpeed = speed - (self.Drag*deltaTime)
            self.Appearance.Dimensions.Radius = newSpeed*4;
            self.Appearance.OffSet = RG_Vector2D(newSpeed*4,newSpeed*4)
            self.Velocity.SetSpeed(newSpeed);
        return 
    
    def WindowRender(self):
        return super().WindowRender()
    
    pass;
