from .Math import*
from .RenderingObjects import*
import RGame.Physics
import RGame.Rendering
import threading;

class RG_Window(threading.Thread):
    
    # ----------------------------------
    #            Variables:
    # ----------------------------------
    Window:Tk = Tk(screenName="Animation");
    ObjectList:list = [];
    
    # ----------------------------------
    #          Base Functions:
    # ----------------------------------
    # Constructor
    def __init__(self, script, physicsTickInterval:int = 10, frameRate:float = 30, spriteList = [], ) -> None:
        threading.Thread.__init__(self)
        self.ObjectList = spriteList
        self.Script = script;
        self.PhysicsManager:RGame.Physics.RG_PhysicsManager = RGame.Physics.RG_PhysicsManager(self, self.ObjectList, physicsTickInterval);
        self.RenderingManager:RGame.Rendering.RG_RenderingManager = RGame.Rendering.RG_RenderingManager(self, frameRate, self.ObjectList);
        pass
    
    def Start(self):
        self.start();
        self.RenderingManager.StartRendering();
        self.PhysicsManager.StartPhysics();
        pass;

    def callback(self):
        self.root.quit()
        self.RenderingManager.End();
        self.PhysicsManager.End();
        
    def run(self):
        self.root = self.Window;
        self.root
        self.RenderingManager.StartRendering();
        self.Window.mainloop();
        pass;
    
    