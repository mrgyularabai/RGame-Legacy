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
                
                if(self.FailedTickCount == self.TickFailLimit): 
                    print(f"Physics tick failed count went over failsafe. Current failsafe: {self.TickFailLimit}.\n\n ")
                    raise e;
                pass;
            
            time.sleep(self.TimeInterval/1000)
            
            pass;
        
        print("Physics successfully ended")
        self.Ended = True;
        
        pass;
    
    def Tick(self):
        
        self.BlockTick = True;
        
        #Timedifference
        deltaTime = Decimal(time.perf_counter()-self.LastTick + self.TimeInterval);
        self.LastTick = time.perf_counter();
        deltaTime/=Decimal(self.TimeInterval);
         
        #MainScript
        self.MainScriptCaller.PhysicsTick(deltaTime);
        
        #Loop
        for Scr in self.Scripts:
            Scr.PhysicsTick(deltaTime);
            pass;
        
        #Timedifference
        deltaTimeP = Decimal(time.perf_counter()-self.LastTick + self.TimeInterval);
        self.LastTick = time.perf_counter();
        deltaTimeP/=Decimal(self.TimeInterval);
        
        deltaTime += deltaTimeP;
        
        #Loop
        for obj in self.ObjectList:
            obj.Tick(deltaTime);
            pass;
        
        self.BlockTick = False;
        
        pass;
    
    def End(self):
        
        print("Ending physics")
        self.Run = False;
        
        pass;
    
    pass;