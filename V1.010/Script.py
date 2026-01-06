from RGame.Script import RG_Script;
from RGame.SDL import*
from RGame.GFX import*

class ScriptTest(RG_Script):
    color = [100,100,100]
    def PhysicsTick(self, deltaTime):
        self.Bounce()
        
    def Render(self):
        #R
        self.color[0] += 1;
        if(self.color[0] > 254):
            self.color[0] = 0
        #G
        self.color[1] += 2;
        if(self.color[1] > 254):
            self.color[1] = 0
        #B
        self.color[2] += 1;
        if(self.color[2] > 254):
            self.color[2] = 0
            
        self.Appearance.Color = RGBtoColor(self.color[0],self.color[1],self.color[2])
        self.Appearance.Render()
        
    pass;
