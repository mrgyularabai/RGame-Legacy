from RGame.Math import*;
from RGame.Sprites import*;
from RGame.Script import*;
import random;

def CreateBall(radius:Decimal = 25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Ball") -> RG_Script:
    Script = RG_Script(RG_Ball(position, velocity, Decimal(radius), color, name));
    return Script;

def CreateRectangle(width:Decimal = 25, height:Decimal =25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Rect") -> RG_Script:
    Script = RG_Script(RG_Rectangle(position=position, width=Decimal(width), height=Decimal(height), velocity=velocity, color=color, name=name ));
    return Script;

def CreateSpriteBall(radius:Decimal = 25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Rect") -> RG_Sprite:
    ball = RG_Ball(position, velocity, Decimal(radius), color, name);
    return ball;

def CreateSpriteRectangle(width:Decimal = 25, height:Decimal =25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Rect") -> RG_Sprite:
    rect = RG_Rectangle(position=position, width=Decimal(width), height=Decimal(height), velocity=velocity, color=color, name=name );
    return rect;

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