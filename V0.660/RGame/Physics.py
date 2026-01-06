
from .Math import*
import threading
import time


class RG_PhysicsManager:
    
    ObjectList:list = [];
    
    PhyThread:threading.Thread = threading.Thread();
    
    BlockTick:bool = False;
    Run:bool = True;
    TestEnd:int = True;
    TimeInterval:int = 1;
    Scripts:list = [];
    
    TickFailLimit:int = 20;
    FailedTickCount:int = 0;
    
    pixelsPerSecond:bool = False;
    
    Ended = False
        
    def __init__(self, mainScriptCaller, scripts:list = [], ObjectList:list = [], interval:int = 10, failedTickLimit:int = 20, pixelsPerSecond:bool = False) -> None:
        print("Started initializing physics.");
        
        #Variables
        try:
            self.ObjectList = ObjectList;
            self.TickFailLimit = failedTickLimit;
            self.MainScriptCaller = mainScriptCaller;
            self.Scripts = scripts;
            self.pixelsPerSecond = pixelsPerSecond;
            if(self.pixelsPerSecond) : interval = 1000;
            self.TimeInterval = interval;
        except Exception as e:
            print("Failed to initialize physics.");
            raise e;
        
        #Thread
        try:
            self.PhyThread = threading.Thread(target=self.Physics);
            self.PhyThread.name = "Physics Thread";
        except Exception as e:
            print("Failed to initialize physics thread.");
            raise e;
        
        
        print("Successfully initialized physics.");
        pass;
    
    def StartPhysics(self):
        
        print("Starting physics")
        
        try:
            self.PhyThread.start();
        except Exception as e:
            print("Failed to start physics")
            raise e;
            
        pass;
    
    def Physics(self):
        print("Successfully started physics thread.")
        
        self.LastTick = time.perf_counter();
        while self.Run:
            try:
                if(not self.BlockTick):self.Tick();
                
            except Exception as e:
                
                self.FailedTickCount += 1;
                self.BlockTick = False
                if(self.FailedTickCount == self.TickFailLimit): 
                    print(f"\n\nFailed physics tick count went over failsafe.\nCurrent failsafe: {self.TickFailLimit}.\nProblem:\n\n{e}\n\n")
                    self.End()
                pass;
            
            time.sleep(self.TimeInterval/1000)
            
            pass;
        
        print("Physics successfully ended")
        self.Ended = True;
        
        pass;
    
    def Tick(self):
        
        self.BlockTick = True;
         
        #MainScript
        self.MainScriptCaller.PhysicsTick(self.deltaTime());
        
        self.ScriptTick();
        
        self.Move();
        
        #Timedifference
        self.LastTick = time.perf_counter();

        self.BlockTick = False;
        
        pass;
    
    def Move(self):

        for object in self.ObjectList:

            self.doMove(object);

            pass;
        pass;

    def doMove(self, object):

        object.Tick(self.deltaTime());

        pass;

    def ScriptTick(self):

        for script in self.Scripts:

            self.doScriptTick(script);

            pass;
        pass;

    def doScriptTick(self,script):
        
        script.PhysicsTick(self.deltaTime());

        pass;
    
    def deltaTime(self):
        
        deltaTime = (time.perf_counter()-self.LastTick)*1000;
        deltaTime /= self.TimeInterval;
        return float(deltaTime);
    
    def End(self):
        if(self.Run):
            print("Ending physics")
            self.Run = False;
        
        pass;
    
    def SetSpeed(self,speed):
        self.TimeInterval = speed;
        pass;
    pass;