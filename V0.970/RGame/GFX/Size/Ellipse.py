from ._size import*

class RG_SizeEllipse(RG_Size):
    
    @property
    def RadiusX(self):
        return self.Width / 2;
    
    @RadiusX.setter
    def RadiusX(self,newVal): 
        self.Width = newVal*2;
        pass;
    
    @property
    def RadiusY(self):
        return self.Height / 2;
    
    @RadiusY.setter
    def RadiusY(self,newVal): 
        self.Height = newVal*2;
        pass;
    
    
    def __init__(self, radiusX = 100, radiusY = 100) -> None:
        self.RadiusX = radiusX;
        self.RadiusY = radiusY;
        pass
    
    def __eq__(self, other) -> bool:
        if(not type(other) is RG_SizeEllipse): return False;
        return self.Width == other.Width and self.Height == other.Height;
    
    def __str__(self) -> str:
        return "Ellipse Size: (RadiusX: " + str(self.RadiusX) + ", RadiusY: " + str(self.RadiusY) + ")";
    
    pass;