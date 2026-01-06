from RGame.Math import*;
from RGame.Sprites import*;
from RGame.Script import*

def CreateBall(radius:int = 25, position:RG_Position = RG_Position(0,0), velocity:RG_Velocity = RG_Velocity(0,0), color:str = "Black", name = "Ball") -> RG_Script:
    Script = RG_Script(RG_Ball(position, velocity, radius, color, name));
    Script.Activate();
    return Script;