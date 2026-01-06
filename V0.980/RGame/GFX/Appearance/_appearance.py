from ...SDL.Math import*;
from tkinter import*;

#----------------------------------
#----------------------------------
#            Appearance
#----------------------------------
#----------------------------------        
class RG_AppearanceType:
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Active:bool = True;
    
    Created:bool = False;
    _canvasID:str = "";
    OffSet:RG_Vector2D = RG_Vector2D(0,0);
    
    def __init__(self, canvas) -> None:
        self._screen = canvas;
        pass;
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def CreateGraphics(self, spritePosition:RG_Position2D):
        
        self.Created = True;
        self.Active = True;
        self._canvasID = self._createGfx( spritePosition);
        
        pass;
    
    def _createGfx(self, spritePosition:RG_Position2D) -> str:
        
        pass;
    
    def _configureGfx(self):
        
        pass;
    
    
    def DeleteGraphics(self):
        self.Created = False;
        self.Active = False;
        self._screen.delete(self._canvasID);
        self._canvasID = "";
        pass;
    
    def Render(self, spritePosition:RG_Position2D):
        #Check for state change
        if(self.Active): self._screen.itemconfig(self._canvasID, state = "normal");
        else: self._screen.itemconfig(self._canvasID, state = "hidden");
        
        #Move to sprite location
        # to do 
        absolutePosition = spritePosition + self.OffSet;
        self._screen.moveto(self._canvasID, int(absolutePosition.X), int(absolutePosition.Y));
        self._configureGfx()
        pass;
    
    
    pass;