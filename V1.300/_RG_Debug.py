from RGame.SDL.Log import*


# Imports

try:
    
    if __name__ == '__main__':
        print("Started | Main\n")
        import MainScript
        import os
        os.system("color 00")
        mainScript = MainScript.MainScript()
        if not (mainScript.BeforeStop):
            mainScript.MainPhysics.End()
        input("\nFinished | Main (press enter to close window): ");
except RG_Exception as e:
    if not (e.Value is None):
        LogFatal(e.Message, e.Value)
    else: 
        LogFatal(e.Message)
except Exception as e:
    if(len(e.args)>0):
        LogFatal(e.args[0])
    
