from threading import Thread;
from ctypes import*
import time
from ..SDL.Time import Pause, PauseInit;

class RG_Physics:
    Tis = c_void_p()
    ReferenceKeeper = [];
    
    def __init__(self, mainScriptTick, interval, name) -> None:
        
        try:
            self.C_Physics = cdll.LoadLibrary(".\\RGame\\Physics\\Physics.dll");
        except:
            raise FileNotFoundError("Physics.dll was not found by RGame. ")
        
        try: 
            self.MainScriptTick =(mainScriptTick);
            self.interr = interval;
        except:
            raise TypeError("MainScript.PhysicsTick doesn't have 3 arguments")
        
        try:
            
            self.C_Physics.New_CRG_Physics.restype = c_void_p;
            self.C_Physics.New_CRG_Physics.argtypes = [CFUNCTYPE(None,c_double,py_object),c_double,c_char_p];
            
            self.C_Physics.Del_CRG_Physics.argtypes = [c_void_p];
            
            self.C_Physics.CRG_Physics_Start.argtypes = [c_void_p];
            
            self.C_Physics.CRG_Physics_End.argtypes = [CFUNCTYPE(None,c_double,py_object)];
            
            self.C_Physics.CRG_Physics_Add.argtypes = [c_void_p,CFUNCTYPE(None,c_double)];
            
            self.C_Physics.CRG_Physics_Remove.argtypes = [c_void_p,CFUNCTYPE(None,c_double)];
            
            self.C_Physics.CRG_Physics_Exists.argtypes = [c_void_p,CFUNCTYPE(None,c_double)];
            self.C_Physics.CRG_Physics_Exists.restype = c_bool;
            
            
            #self.Tis = self.C_Physics.New_CRG_Physics(self.MainScriptTick,interval,c_char_p(name.encode('utf-8')));
        except Exception as e:
            raise e;
        
        pass;
    """
    def __del__(self):
        if(self.Tis == c_void_p()):return;
        #self.End();
        #self.C_Physics.Del_CRG_Physics(self.Tis);
        del self.Tis;
        del self.ReferenceKeeper;
        del self.PyThread;
        del self.C_Physics;
        pass;
    """
    
    def Start(self):
        self.PyThread = Thread(target=self.doStart);
        self.PyThread.start();
        pass;
    def doStart(self):
        self.MainScriptTick (-1,"__init")
        tim = time.perf_counter_ns();
        self.MainScriptTick (-1,"__timer")
        waitlim = time.perf_counter_ns() - tim;
        tim = time.perf_counter_ns();
        PauseInit()
        while True:
            timest = time.perf_counter_ns();
            
            self.MainScriptTick ((time.perf_counter_ns()-tim)/(self.interr*1000000000),"tester")
            
            for obj in self.ReferenceKeeper:
                obj((time.perf_counter_ns()-tim)/(self.interr*1000000000))
                pass;
            
            if(self.interr > waitlim/1000000000) : Pause(self.interr)
            
            tim = timest;
            
            pass;
            
        #self.C_Physics.CRG_Physics_Start(self.Tis);
        pass;
    
    def End(self):
        self.C_Physics.CRG_Physics_End(self.Tis);
        pass;
    
    def Add(self, script):
        self.ReferenceKeeper.append(script.PhysicsTick)
        #self.C_Physics.CRG_Physics_Add(self.Tis, self.ReferenceKeeper[-1]);
        pass;
    
    def Remove(self, script):
        self.C_Physics.CRG_Physics_Remove(self.Tis, self.ReferenceKeeper[self.ReferenceKeeper.index(CFUNCTYPE(None,c_double)(script.PhysicsTick))]);
        self.ReferenceKeeper.remove(CFUNCTYPE(None,c_double)(script.PhysicsTick))
        pass;
    
    def Exists(self, script) -> bool:
        return 0 < self.ReferenceKeeper.count(CFUNCTYPE(None,c_double)(script.PhysicsTick))
    
    
    pass;
