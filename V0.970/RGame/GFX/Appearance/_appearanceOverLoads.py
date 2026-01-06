from ...SDL.Math import*;
from ..Size import*
from tkinter import*;
from ._appearance import*;
import os 

#----------------------------------
#----------------------------------
#            Appearance
#----------------------------------
#----------------------------------        

class RG_App_Label(RG_AppearanceType):
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Color:str = None
    FontColor:str = "Black";
    FontSize:int = 12;
    Text:str = "Label Text";
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self,screen:Canvas, text = "Label Text", color:str = None, fontType = "times", fontSize:int = 12, fontColor:str = "Black", offset:RG_Vector2D = RG_Vector2D(0,0)) -> None:
        self._screen = screen;
        self.FontSize = fontSize;
        self.FontColor = fontColor;
        self.Color = color
        self.OffSet = offset*-1;
        self.Text = text
        self.FontType = fontType;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shape: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions) + ", Color: " + str(self.Color) + ", OffSet: " + str(self.OffSet) + ")";
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def _createGfx(self, spritePosition:RG_Position2D):
        
        absolutePosition = spritePosition + self.OffSet;
        try:
            if(self.Color == None):
                ID = self._screen.create_text(
                    absolutePosition.X, absolutePosition.Y, 
                    font=str(self.FontType) + " " + str(self.FontSize),
                    text= self.Text
                    );
            else:
                ID = self._screen.create_text(
                    absolutePosition.X, absolutePosition.Y, 
                    fill=self.Color,
                    font=str(self.FontType) + " " + str(self.FontSize),
                    text= self.Text
                    )
        except Exception as e:
            print(e)
        return ID;
    pass;

class RG_App_Shape(RG_AppearanceType):
    
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Color:str = "Black";
    Dimensions:RG_Size = RG_Size(50,50);
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self,screen:Canvas, dimensions:RG_Size  = RG_Size(50,50), color:str = "Black", offset:RG_Vector2D = RG_Vector2D(0,0)) -> None:
        self.Dimensions = dimensions;
        self.Color = color;
        self.OffSet = offset*-1;
        self._screen = screen;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shape: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions) + ", Color: " + str(self.Color) + ", OffSet: " + str(self.OffSet) + ")";
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def _createGfx(self, spritePosition:RG_Position2D):
        
        absolutePosition = spritePosition + self.OffSet;
        ID = self._screen.create_rectangle(
            absolutePosition.X, absolutePosition.Y, 
            absolutePosition.X + self.Dimensions.Width, absolutePosition.Y + self.Dimensions.Height,
            fill=self.Color
            );
        return ID;
        
    pass;
    
class RG_App_Rectangle(RG_App_Shape):
    pass;
    
class Rg_App_Circle(RG_App_Shape):
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self,screen:Canvas, radius:float = 0.0, color: str = "Black", offset: RG_Vector2D = RG_Vector2D()) -> None:
        super().__init__(screen, RG_SizeEllipse(radius,radius), color=color, offset=offset);
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shape: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions) + ", Color: " + str(self.Color) + ", OffSet: " + str(self.OffSet) + ")";

    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def _createGfx(self, spritePosition: RG_Position2D) -> str:
        absolutePosition = spritePosition + self.OffSet;
        ID = self._screen.create_oval(
            absolutePosition.X, absolutePosition.Y, 
            absolutePosition.X + Decimal(self.Dimensions.Width), absolutePosition.Y + Decimal(self.Dimensions.Width),
            fill=self.Color
            );
        return ID;
    
    pass;

class RG_App_Shader(RG_AppearanceType):
    def __init__(self,screen:Canvas, fileLocation:str = "RGame\\RGamePic.png", offset: RG_Vector2D = RG_Vector2D()) -> None:
        if(not os.path.exists(fileLocation)): raise FileExistsError(f"Picture {fileLocation} doesn't exist.");
        self.Location = fileLocation;
        self.OffSet = offset*-1;
        self._screen = screen;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shader: (ShaderID: " + str(self._canvasID) + ", File Location: " + str(self.Location) + ", OffSet: " + str(self.OffSet) + ")";

    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def _createGfx(self, spritePosition: RG_Position2D) -> str:
        absolutePosition = spritePosition + self.OffSet;
        self.Image = PhotoImage(file = self.Location)
        ID = self._screen.create_image(
            absolutePosition.X, absolutePosition.Y,
            image=self.Image
            );
        return ID;
    pass;