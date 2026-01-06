#----------------------------------
#----------------------------------
#            Imports
#----------------------------------
#----------------------------------
from tkinter import*
from .Math import*;
from RGame.MAIN import MainWindow;
import os 




#----------------------------------
#----------------------------------
#        Dimensions
#----------------------------------
#----------------------------------
class RG_Dimensions:
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def GetHeight(self) -> float:
        return 0.0;
    def GetWidth(self) -> float:
        return 0.0;
    pass;

class RG_EllipseDimensions(RG_Dimensions):
    
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    RadiusWidth:float = 0.0;
    RadiusHeight:float = 0.0;
    
    # ----------------------------------
    #           Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self, radiusWidth:float = 0.0, radiusHeight:float = 0.0) -> None:
        self.RadiusWidth = radiusWidth;
        self.RadiusHeight = radiusHeight;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Ellipse Dimension: (Radius Width: " + str(self.RadiusX) + ", Radius Height: " + str(self.RadiusY) + ")";
    
    # Equals
    def __eq__(self, other: RG_Dimensions) -> bool:
        if(not type(other) == RG_EllipseDimensions): return False;
        return self.RadiusWidth == other.RadiusWidth and self.RadiusHeight == other.RadiusHeight;
    
    # ----------------------------------
    #           Functions:
    # ----------------------------------
    def GetHeight(self) -> float:
        return 2*self.RadiusHeight;
    
    def GetWidth(self) -> float:
        return 2*self.RadiusWidth;
    
    pass;

class RG_CircleDimensions(RG_Dimensions):
    
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Radius:float = 0.0;
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self, radius:float = 0.0) -> None:
        self.Radius = radius;
        pass;
    
    # Equals
    def __eq__(self, other: RG_Dimensions) -> bool:
        if(not type(other) == RG_CircleDimensions): return False;
        return self.Radius == other.Radius;
    
    # To String
    def __str__(self) -> str:
        return "Circle Dimensions: (Radius: " + str(self.Radius) + ")";
    
    # ----------------------------------
    #             Functions:
    # ----------------------------------
    def GetPointToPoint(self, point1:RG_Point2D, point2:RG_Point2D):
        self.Radius = (point1 - point2).GetLength();
        pass;
    
    def GetHeight(self) -> float:
        return self.Radius * 2;
    
    def GetWidth(self) -> float:
        return self.Radius*2;
    
    pass;

class RG_RectangleDimensions(RG_Dimensions):
    
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Width:float = 0.0;
    Height:float = 0.0;
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self, width:float = 0.0, height:float = 0.0) -> None:
        self.Width = width;
        self.Height = height;
        pass;
    
    # Equals
    def __eq__(self, other: RG_Dimensions) -> bool:
        if(not type(other) == RG_RectangleDimensions): return False;
        return self.Width == other.Width and self.Height == other.Height;
    
    # To String
    def __str__(self) -> str:
        return "Rectangle Dimensions: (Width: " + str(self.Width) + ", Height: " + str(self.Height) + ")";
    
    # ----------------------------------
    #             Functions:
    # ----------------------------------
    def GetPointToPoint(self,pointTopLeft:RG_Point2D, pointBottomRight:RG_Point2D):
        vecDistance = pointBottomRight-pointTopLeft;
        self.Width = vecDistance.X;
        self.Height = vecDistance.Y;
        pass;
    
    def GetHeight(self) -> float:
        return self.Height;
    
    def GetWidth(self) -> float:
        return self.Width;
    
    pass;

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
    _created:bool = False;
    _canvasID:str = "";
    OffSet:RG_Vector2D = RG_Vector2D(0,0);
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def _createGraphics(self,screen:Canvas, spritePosition:RG_Position):
        self._created = True;
        
        self._canvasID = self.CreateGfx(screen, spritePosition);
        
        pass;
    
    def CreateGfx(self,screen:Canvas, spritePosition:RG_Position) -> str:
        
        pass;
    
    
    def _deleteGraphics(self,screen:Canvas):
        self._created = False;
        screen.delete(self._canvasID);
        self._canvasID = "";
        pass;
    
    def Render(self,screen:Canvas, spritePosition:RG_Position):
        #Check for state change
        if(self.Active and not self._created): self._createGraphics(screen, spritePosition);
        if(not self.Active and self._created): self._deleteGraphics(screen);
        
        #Move to sprite location
        # to do 
        absolutePosition = spritePosition - self.OffSet;
        screen.moveto(self._canvasID, int(absolutePosition.X), int(absolutePosition.Y));
        pass;
    
    def Activate(self):
        self.Active = True;
        pass;
    
    def Deactivate(self):
        self.Active = False;
        pass;
    
    pass;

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
    def __init__(self, text = "Label Text", color:str = None, fontType = "times", fontSize:int = 12, fontColor:str = "Black", offset:RG_Vector2D = RG_Vector2D(0,0)) -> None:
        
        self.FontSize = fontSize;
        self.FontColor = fontColor;
        self.Color = color
        self.OffSet = offset;
        self.Text = text
        self.FontType = fontType;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shape: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions) + ", Color: " + str(self.Color) + ", OffSet: " + str(self.OffSet) + ")";
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def CreateGfx(self,screen:Canvas, spritePosition:RG_Position):
        
        absolutePosition = spritePosition - self.OffSet;
        try:
            if(self.Color == None):
                ID = screen.create_text(
                    absolutePosition.X, absolutePosition.Y, 
                    font=str(self.FontType) + " " + str(self.FontSize),
                    text= self.Text
                    );
            else:
                ID = screen.create_text(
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
    Dimensions:RG_Dimensions = RG_RectangleDimensions(50,50);
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self, dimensions:RG_Dimensions  = RG_RectangleDimensions(50,50), color:str = "Black", offset:RG_Vector2D = RG_Vector2D(0,0)) -> None:
        self.Dimensions = dimensions;
        
        self.Color = color;
        self.OffSet = offset;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shape: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions) + ", Color: " + str(self.Color) + ", OffSet: " + str(self.OffSet) + ")";
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def CreateGfx(self,screen:Canvas, spritePosition:RG_Position):
        
        absolutePosition = spritePosition - self.OffSet;
        ID = screen.create_rectangle(
            absolutePosition.X, absolutePosition.Y, 
            absolutePosition.X + self.Dimensions.GetWidth(), absolutePosition.Y + self.Dimensions.GetHeight(),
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
    def __init__(self, radius:float = 0.0, color: str = "Black", offset: RG_Vector2D = RG_Vector2D()) -> None:
        super().__init__(RG_CircleDimensions(radius), color=color, offset=offset);
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shape: (ShapeID: " + str(self._canvasID) + ", Dimensions: " + str(self.Dimensions.Radius) + ", Color: " + str(self.Color) + ", OffSet: " + str(self.OffSet) + ")";

    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def CreateGfx(self, screen: Canvas, spritePosition: RG_Position) -> str:
        absolutePosition = spritePosition - self.OffSet;
        ID = screen.create_oval(
            absolutePosition.X, absolutePosition.Y, 
            absolutePosition.X + Decimal(self.Dimensions.GetWidth()), absolutePosition.Y + Decimal(self.Dimensions.GetWidth()),
            fill=self.Color
            );
        return ID;
    
    pass;

class RG_App_Shader(RG_AppearanceType):
    def __init__(self, fileLocation:str = "RGame\\RGamePic.png", offset: RG_Vector2D = RG_Vector2D(), Dimensions:RG_RectangleDimensions = RG_RectangleDimensions(50,50)) -> None:
        if(not os.path.exists(fileLocation)): raise FileExistsError(f"Picture {fileLocation} doesn't exist.");
        self.Location = fileLocation;
        self.OffSet = offset;
        self.Dim = Dimensions;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Shader: (ShaderID: " + str(self._canvasID) + ", File Location: " + str(self.Dimensions.Radius) + ", OffSet: " + str(self.OffSet) + ")";

    # ----------------------------------
    #            Functions:
    # ----------------------------------
    def CreateGfx(self, screen: Canvas, spritePosition: RG_Position) -> str:
        absolutePosition = spritePosition - self.OffSet;
        self.Image = PhotoImage(file = self.Location)
        ID = screen.create_image(
            absolutePosition.X, absolutePosition.Y,
            image=self.Image
            );
        return ID;
    pass;
  
#----------------------------------
#----------------------------------
#            Base
#----------------------------------
#----------------------------------
class RG_Sprite:
    
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Velocity:RG_Velocity = RG_Velocity(0,0);
    Position:RG_Position = RG_Position(0,0);
    PositionF:RG_Position = RG_Position(0,0);
    Appearance:RG_AppearanceType = RG_App_Shape();
    Name:str = "ball";
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), appearance:RG_AppearanceType = RG_App_Shape(), name:str = "sprite") -> None:
        self.Position = position;
        self.Velocity = velocity;
        self.Appearance = appearance;
        self.Name = name;
        self.ScreenWidth = MainWindow.WindowWidth;
        self.ScreenHeight = MainWindow.WindowHeight;
        pass;
    
    # To String
    def __str__(self) -> str:
        return "Sprite: (Velocity: " + self.Velocity.__str__() + ", Position:" + self.Position.__str__();
    
    # ----------------------------------
    #            Functions:
    # ----------------------------------
    
    def Render(self, screen:Canvas):
        self.Appearance.Render(screen, self.PositionF);
        pass
    
    def Tick(self,deltaTime:Decimal):
        vel =  self.Velocity*deltaTime;
        self.Position.Move(vel);
        self.PositionF = RG_Position(self.Position.X, self.Position.Y);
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

        if(pos.X >=  self.ScreenWidth - self.Appearance.Dimensions.GetWidth()): 
            self.Position.X = self.ScreenWidth - self.Appearance.Dimensions.GetWidth() + self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        if(pos.Y < 0): 
            self.Position.Y = self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        if(pos.Y >=  self.ScreenHeight - self.Appearance.Dimensions.GetHeight()): 
            self.Position.Y = self.ScreenHeight - self.Appearance.Dimensions.GetHeight() + self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        return bounced;
    
    # axial bounce
    def BounceTopBottom(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        
        if(pos.Y < 0): 
            self.Position.Y = self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;

        if(pos.Y >=  self.ScreenHeight - self.Appearance.Dimensions.GetHeight()): 
            self.Position.Y = self.ScreenHeight - self.Appearance.Dimensions.GetHeight() + self.Appearance.OffSet.Y;
            self.Velocity.Y *= -1;
            bounced = True;
        
        return bounced;
    
    def BounceLeftRight(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        
        if(pos.X < 0 ): 
            self.Position.X = self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;

        if(pos.X >=  self.ScreenWidth - self.Appearance.Dimensions.GetWidth()): 
            self.Position.X = self.ScreenWidth - self.Appearance.Dimensions.GetWidth() + self.Appearance.OffSet.X;
            self.Velocity.X *= -1;
            bounced = True;
        
        return bounced;
    
    # sides bounce
    def BounceRight(self):
        pos = self.Position - self.Appearance.OffSet;
        bounced = False;
        
        if(pos.X >=  self.ScreenWidth - self.Appearance.Dimensions.GetWidth()): 
            self.Position.X = self.ScreenWidth - self.Appearance.Dimensions.GetWidth() + self.Appearance.OffSet.X;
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

        if(pos.Y >=  self.ScreenHeight - self.Appearance.Dimensions.GetHeight()): 
            self.Position.Y = self.ScreenHeight - self.Appearance.Dimensions.GetHeight() + self.Appearance.OffSet.Y;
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
    
    pass;

class RG_Ball(RG_Sprite):
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    def __init__(self, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), radius:Decimal = 25, color:str = "Black", name:str = "ball"):
        self.Radius = radius
        self.Color = color;
        super().__init__(position = position, velocity = velocity, appearance = Rg_App_Circle(self.Radius,self.Color,RG_Vector2D(self.Radius,self.Radius)), name=name);
        pass;
    
    pass;

class RG_Rectangle(RG_Sprite):
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    def __init__(self, position:RG_Position = RG_Position(0,0), width:Decimal = 25, height:Decimal = 25, velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name:str = "ball"):
        self.Width = width;
        self.Height = height;
        self.Color = color;
        super().__init__(position = position, velocity = velocity, appearance = RG_App_Rectangle(RG_RectangleDimensions(self.Width,self.Height),self.Color), name=self.Name);
        pass;
    
    pass;

class RG_Label(RG_Sprite):
    
    def __init__(self, text = "Label Text", position: RG_Position = RG_Position(), velocity: RG_Velocity = RG_Velocity(),fontType = "times", fontColor = "Black", fontSize = 12, offset = RG_Vector2D(), color = None, name: str = "Label") -> None:
        self.Color = color;
        super().__init__( position=position, velocity=velocity, appearance=RG_App_Label( text = text,fontType = fontType, color = color, fontColor = fontColor, fontSize = fontSize, offset = offset), name=name)
#self.canvas.itemcongig(mytext, text="text has changed!")