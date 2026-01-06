from RGame.Script import RG_Script;

class ScriptTest(RG_Script):
    
    def Start(self):
        self.Drag = self.MainScript.Drag;
        self.count = 0;
        pass;
    
    def PhysicsTick(self, deltaTime):
        speed = self.Velocity.GetSpeed();
        if(self.Bounce()):
            speed += 0.3;
        if(speed < self.Drag*deltaTime): 
            self.__del__();
        else: 
            newSpeed = speed - (self.Drag*deltaTime)
            self.Velocity.SetSpeed(newSpeed);
        return 
    
    def WindowRender(self):
        return super().WindowRender()
    
    pass;
