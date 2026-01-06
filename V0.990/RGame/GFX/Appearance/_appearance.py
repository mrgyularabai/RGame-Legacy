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
    
    Created:bool = False;
    _canvasID:str = "";
    OffSet:RG_Vector2D = RG_Vector2D(0,0);
    Visible = True;
    
    def __init__(self, canvas:Canvas) -> None:
        self._screen:Canvas = canvas;
        pass;
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def CreateGraphics(self, spritePosition:RG_Position2D):
        self.Visible = True;
        self.Created = True;
        self._canvasID = self._createGfx( spritePosition);
        
        pass;
    
    def _createGfx(self, spritePosition:RG_Position2D) -> str:
        
        pass;
    
    def _configureGfx(self):
        
        pass;
    
    
    def DeleteGraphics(self):
        self.Created = False;
        self.Visible = False;
        self._screen.delete(self._canvasID);
        self._canvasID = "";
        pass;
    
    def Hide(self):
        self._screen.itemconfigure(self._canvasID,)
        self._screen.itemconfig(self._canvasID, state = "hidden");
        self.Visible = False;
        pass;
    
    def Show(self):
        self._screen.itemconfigure(self._canvasID,)
        self._screen.itemconfig(self._canvasID, state = "normal");
        self.Visible = True;
        pass;
    def MoveTo(self,x,y):
        
        self._screen.moveto(self._canvasID, int(x-self.OffSet.X), (int(self._screen.winfo_height()-y-self.OffSet.Y)));
        
    def Render(self, spritePosition:RG_Position2D):
        if(not self.Visible): return;
        self._screen.moveto(self._canvasID, int(spritePosition.X-self.OffSet.X), int(self._screen.winfo_height()-spritePosition.Y)-self.OffSet.Y);
        self._configureGfx()
        pass;
    
    
    pass;