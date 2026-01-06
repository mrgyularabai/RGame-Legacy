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
    def __init__(self,mainScript, done, trigger:int ) -> None:
        self.Done = done;
        self.MainScript = mainScript;
        self._trigger = trigger;
        self._count = 0;
        self.subscribe();
        pass
    
    def PhysicsTick(self,deltaTime):
        self._count += deltaTime * self.MainScript.MainPhysics.Value.Interval;
        if(self._count >= self._trigger):
            self.Done();
            self.unSubscribe()
        pass;
    
    def subscribe(self):
        self.MainScript.MainPhysics.Value.Add(self);
        pass;
    
    def unSubscribe(self):
        self.MainScript.MainPhysics.Value.Remove(self);
        del self;
        pass;
    
    pass;

def PauseInit():
    global time;
    time = cdll.LoadLibrary(".\\RGame\\SDL\\Time.dll")
    time.Pause.argtypes = [c_double];
    pass;

def Pause(length):
    global time;
    if(time == None):
        time = cdll.LoadLibrary(".\\RGame\\SDL\\Time.dll")
        time.Pause.argtypes = [c_double];
        pass;
    time.Pause(length);
    pass;