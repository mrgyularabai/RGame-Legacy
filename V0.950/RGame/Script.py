#Imports
#from .MainWin import RG_MainWindow
from .SDL.Reference import ref
from .GFX import*
from .SDL.Math import*

#MainScr class
class RG_Script:
    Activated = False;
    Velocity:RG_Velocity2D = RG_Velocity2D(0,0);
    Position:RG_Position2D = RG_Position2D(0,0);
    PositionF:RG_Position2D = RG_Position2D(0,0);
    Name:str = "Script";
    
    def __init__(self,mainScript, position:RG_Position2D = RG_Position2D(0,0), velocity:RG_Velocity2D = RG_Velocity2D(0,0), appearance:RG_AppearanceType = None, name:str = "Script") -> None:
        self.Before();
        self.Position = position;
        self.PositionF = RG_Position2D(self.Position.X, self.Position.Y);
        self.Velocity = velocity;
        self.Name = name;
        self.MainScript = mainScript;
        self.MainWindow = self.MainScript.MainWindow;
        if(appearance == None): self.Appearance = RG_App_Shape(self.MainWindow.Screen)
        else: self.Appearance = appearance;
        self.ScreenWidth = self.MainWindow.WindowWidth;
        self.ScreenHeight = self.MainWindow.WindowHeight;
        self.MainPhysics = self.MainScript.MainPhysics;
        self.Appearance.CreateGraphics(self.Position)
        self.Start();
        self.Activate()
        pass;
    
    def __del__(self):
        self.Deactivate()
        self.Appearance.DeleteGraphics()
        pass;
    
    def Activate(self):
        self.Activated = True;
        self.MainPhysics.Add(self);
        self.MainWindow.Add(self);
        pass;
    
    def Deactivate(self):
        self.Activated = False;
        self.MainPhysics.Remove(self);
        self.MainWindow.Remove(self);
        pass;
    
    
    # ----------------------------------
    #          Bounce:
    # ----------------------------------
    
    def Bounce(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        if(pos.X < 0 ): 
            self.Position.X = self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        if(pos.X >=  self.ScreenWidth - self.Appearance.Dimensions.Width): 
            self.Position.X = self.ScreenWidth - self.Appearance.Dimensions.Width + self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        if(pos.Y < 0): 
            self.Position.Y = self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        if(pos.Y >=  self.ScreenHeight - self.Appearance.Dimensions.Height): 
            self.Position.Y = self.ScreenHeight - self.Appearance.Dimensions.Height + self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        return bounced;
    
    # axial bounce
    def BounceY(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        
        if(pos.Y < 0): 
            self.Position.Y = self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        if(pos.Y >=  self.ScreenHeight - self.Appearance.Dimensions.Height): 
            self.Position.Y = self.ScreenHeight - self.Appearance.Dimensions.Height + self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;
        
        return bounced;
    
    def BounceX(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        
        if(pos.X < 0 ): 
            self.Position.X = self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        if(pos.X >=  self.ScreenWidth - self.Appearance.Dimensions.Width): 
            self.Position.X = self.ScreenWidth - self.Appearance.Dimensions.Width + self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;
        
        return bounced;
    
    # sides bounce
    def BounceRight(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        
        if(pos.X >=  self.ScreenWidth - self.Appearance.Dimensions.Width): 
            self.Position.X = self.ScreenWidth - self.Appearance.Dimensions.Width + self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        
        return bounced;
    
    def BounceLeft(self):
        
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        
        if(pos.X < 0 ): 
            self.Position.X = self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        
        return bounced;
    
    def BounceBottom(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;

        if(pos.Y >=  self.ScreenHeight - self.Appearance.Dimensions.Height): 
            self.Position.Y = self.ScreenHeight - self.Appearance.Dimensions.Height + self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        
        return bounced;
    
    def BounceTop(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        
        if(pos.Y < 0): 
            self.Position.Y = self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;
            
        
        return bounced;
    
    
    def Before(self):
        pass;
    
    def Start(self):
        pass;
    
    def Tick(self,deltaTime):
        vel =  self.Velocity*deltaTime;
        self.Position.Move(vel);
        self.PositionF.X = self.Position.X;
        self.PositionF.Y = self.Position.Y;
        self.PhysicsTick(self.MainPhysics.GetDeltaTime())
        pass;
    
    def PhysicsTick(self,deltaTime):
        pass;
    
    def Render(self):
        self.Appearance.Render( self.PositionF);
        self.WindowRender()
        pass;
    
    def WindowRender(self):
        pass;
    
    
    pass;