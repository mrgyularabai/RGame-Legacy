from RGame.Physics import*
from RGame.MainScr import*;
from RGame.SDL import*;
from RGame.GFX import*
from RGame.Script import*


class MainScript(RG_MainScript):
    
    def Main(self):
        
        # Set background colour
        self.MainWindow.WindowBackGround = "White";
        
        # Set physics speed to 0.01 ticks a second
        self.TickInterval = 0.01
        
        # Make a list for balls
        self.MyBalls:list[RG_Circle] = []
        
        
        
        # Create balls in a loop
        for x in range(0,25):
            
            # Choose random velocity
            vel = RG_Velocity2D( RandomFloat(-3,3), RandomFloat(-3,3));
            
            # Set position to the center of the screen
            pos = RG_Position2D(self.MainWindow.WindowWidth/2, self.MainWindow.WindowHeight/2)
            
            # Get random size 
            radius = RandomInt(5,10);
            
            # Choose colour: 
            # half of the time as orange, 
            if(x % 2 == 0): color = "Orange" 
            # half of the time blue
            else: color = "Blue" 
            
            # Make circle
            ball = RG_Circle(self,velocity=vel, position=pos, radius=radius, OffSet=RG_Vector2D(radius,radius),color = color,name=str(x))
            
            # Add the ball to the list
            self.MyBalls.append(ball);
        
        
        
        # Draw balls to the screen
        for ball in self.MyBalls:
            # Draw a ball onto the screen
            ball.Appearance.Render()
            pass
        
        
        self.RGameLabel = RG_Label(self, position = RG_Position2D(280,300), text = "R", fontType="Calibri", fontColor= "#0000FA", fontSize="60")
        self.RGameLabel = RG_Label(self, position = RG_Position2D(320,300), text = "Game", fontType="Calibri", fontColor= "#FFAF00", fontSize="60")
        
        pass;
    
    def PhysicsTick(self, deltatime):
        
        # Make the balls bounce - off of the sides of the screen.
        for ball in self.MyBalls:
            # Make one ball bounce
            ball.Bounce()
            pass
        
        pass;
    
    def Render(self):
        # Put GFX stuff here
        pass;
    
    pass;