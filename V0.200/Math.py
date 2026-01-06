import math;

class Vector2:

    _length = 0.0
    X = 0.0;
    Y = 0.0;

    def __init__(self, x, y):
        self.X = x;
        self.Y = y;
        self.Getlength()
        pass;

    def Getlength(self):
        sqr = self.GetlengthSqr()

        if(self._length * self._length == sqr):
            return self._length;

        self._length = math.sqrt(sqr);
        return self._length;

    def GetlengthSqr(self):
        return self.X*self.X + self.Y*self.Y;

    def Normalise(self):
        leng = self.Getlength()
        self.X /= leng;
        self.Y /= leng;
        pass;

    def SetLength(self,newLength):
        self.Normalise();
        self.X *= newLength;
        self.Y *= newLength;
        pass;

class Velocety(Vector2):

    def SetSpeed(self, speed):
        self.SetLength(speed);
        pass;
    pass;

class Position:

    def __init__(self,rx=0,ry=0 ) -> None:
        x = rx;
        y = ry
        pass;
    
    x = 0.0
    y = 0.0
    def Move(self, vel:Velocety):
        self.X += vel.X;
        self.Y += vel.y;
        pass;
    pass;
