from RGame.Script import RG_Script;
from RGame.SDL import*
from RGame.GFX import*

class ScriptTest(RG_Script):
    color = [100,100,100]
    def PhysicsTick(self, deltaTime):
        self.speedcoef = 0.1
        self.Bounce()
        #R
        self.color[0] += self.speedcoef*1*deltaTime;
        if(self.color[0] > 254):
            self.color[0] = 0
        #G
        self.color[1] += self.speedcoef*2*deltaTime;
        if(self.color[1] > 254):
            self.color[1] = 0
        #B
        self.color[2] += self.speedcoef*1*deltaTime;
        if(self.color[2] > 254):
            self.color[2] = 0
        
    def Render(self):
            
        self.Appearance.Color = RGBtoColor(int(self.color[0]),int(self.color[1]),int(self.color[2]))
        self.Appearance.Render()
        
    pass;
