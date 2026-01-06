from RGame.Math import*;
from RGame.Sprites import*;
from RGame.Script import*;
import random;

#Create
def CreateImage(mainScript,position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), imageFileLocation = "RGame\\RGamePic.png", Dimensions:RG_RectangleDimensions = RG_RectangleDimensions(100,100), name = "Shader") -> RG_Sprite:
    rect = RG_Script(RG_Sprite(position=position, velocity=velocity, appearance=RG_App_Shader(fileLocation=imageFileLocation,Dimensions=Dimensions), name=name ),mainScript);
    return rect;

def CreateBall(mainScript,radius:Decimal = 25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Ball") -> RG_Script:
    Script = RG_Script(RG_Ball(position, velocity, Decimal(radius), color, name),mainScript);
    return Script;

def CreateRectangle(mainScript,width:Decimal = 25, height:Decimal =25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Rect") -> RG_Script:
    Script = RG_Script(RG_Rectangle(position=position, width=Decimal(width), height=Decimal(height), velocity=velocity, color=color, name=name ),mainScript);
    return Script;

def CreateLabel(mainScript, text:str = "Label Text", position:RG_Position = RG_Position(0,0), velocity: RG_Velocity = RG_Velocity(0,0), fontColor="black", fontType = "times", fontSize=12, color=None, offset = RG_Vector2D(), name: str="Label") -> RG_Script:
    Script = RG_Script(RG_Label(text = text,position=position, velocity=velocity, fontType = fontType, fontColor=fontColor,fontSize=fontSize, color=color, name=name ,offset=offset),mainScript);
    return Script;


def CreateSprite(position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), imageFileLocation = "RGame\\RGamePic.png", name = "Shader") -> RG_Sprite:
    sprite = RG_Sprite(position=position, velocity=velocity, appearance=RG_App_Shader(fileLocation=imageFileLocation), name=name );
    return sprite;

def CreateSpriteBall(radius:Decimal = 25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Rect") -> RG_Sprite:
    ball = RG_Ball(position, velocity, Decimal(radius), color, name);
    return ball;

def CreateSpriteRectangle(width:Decimal = 25, height:Decimal =25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Rect") -> RG_Sprite:
    rect = RG_Rectangle(position=position, width=Decimal(width), height=Decimal(height), velocity=velocity, color=color, name=name );
    return rect;


#Random
def RandomInt(min:int = 0, max:int = 100):
    random.seed();
    return random.randint(min,max);

def RandomFloat(min:int = -1, max:int = 1):
    random.seed();
    if(min < 0 and max > 0):
        val = random.random() * 2 -1;
    elif(max < 1):
        val = random.random() * -1;
    else:
        val = random.random();
    if(not(min < -1 or max > 1)): return val;
    intval = RandomInt(min,max);
    return intval + val;