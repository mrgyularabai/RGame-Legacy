from ctypes import *
import time


class RG_Counter:
    
    def __init__(self, trigger, recurring = False) -> None:
        self._trigger = trigger;
        self._recurring = recurring;
        self._count = 0;
        pass
    
    @property
    def Finished():
        pass;
    
    @Finished.getter
    def Finished(self):
        if(self._count == -1):return False;
        
        self._count += 1;
        
        if(self._count == self._trigger): 
            
            if(not self._recurring): 
                self._count = -1;
                return True;
            
            self._count = 0;
            return True;
        
        return False; 
           
    pass;

class RG_Timmer:
    def __init__(self,mainScript, done = None, trigger:int = 1) -> None:
        self.Done = done;
        self.MainScript = mainScript;
        self._trigger = trigger;
        self.Count = 0
        self._id = 0
        pass
    
    def Tick(self,deltaTime):
        self.Count += deltaTime * self.MainScript.MainPhysics.Interval;
        if(self.Count >= self._trigger and self.Done != None):
            self.Done();
            self.UnSubscribe()
        pass;
    
    def Reset(self):
        self.Count = 0
        pass;
    
    def Subscribe(self):
        self.MainScript.MainPhysics.Add(self);
        pass;
    
    def UnSubscribe(self):
        self.MainScript.MainPhysics.Remove(self);
        del self;
        pass;
    
    pass;




def TimeInit():
    global tim;
    tim = cdll.LoadLibrary(".\\RGame\\SDL\\Time.dll")
    tim.Pause.argtypes = [c_double];
    #tim.PauseUntil.argtypes = [c_void_p]
    tim.Del_CRG_TimePoint.argtypes = [c_void_p]
    tim.CRG_TimePoint_Difference.argtypes = [c_void_p,c_void_p]
    tim.CRG_TimePoint_Difference.restype = c_double
    tim.CRG_TimePoint_Increament.argtypes = [c_void_p,c_double]
    tim.CRG_TimePoint_Decreament.argtypes = [c_void_p,c_double]
    tim.CRG_Now.restype = c_void_p
    pass;


def Pause(length):
    global tim;
    if(length < 0):return;
    if(tim == None):
        tim = cdll.LoadLibrary(".\\RGame\\SDL\\Time.dll")
        tim.Pause.argtypes = [c_double];
        pass;
    tim.Pause(length);
    pass;


class RG_TimePoint:
    Tis = None
    
    def Now(self):
        global tim;
        self.Tis = tim.CRG_Now();
        
    def Diff(self):
        global tim;
        return tim.CRG_TimePoint_Difference(tim.CRG_Now(), self.Tis)
    
    def __init__(self):
        global tim;
        self.Tis = tim.CRG_Now()
    
    def __del__(self):
        global tim;
        tim.Del_CRG_TimePoint(self.Tis)
        
    def __sub__(self, other):
        global tim;
        if(other is RG_TimePoint):
            return tim.CRG_TimePoint_Difference(self.Tis, other.Tis)
        tim.CRG_TimePoint_Decreament(self.Tis, other)
        
    def __add__(self, other):
        global tim;
        tim.CRG_TimePoint_Increament(self.Tis, other)