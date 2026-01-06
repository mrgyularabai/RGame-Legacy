from tkinter import*;
from Math import*;

class Object:
    Velocity = Velocety(0,0)
    Pos = Position(0,0)
    Shape = ""
    def __init__(self, screen:Canvas, pos:Position, shape):
        self.Shape = shape;
        pass;
    pass;

class Ball(Object):
    def __init__(self, shape):
        super().__init__(shape)
        pass;
    pass;
