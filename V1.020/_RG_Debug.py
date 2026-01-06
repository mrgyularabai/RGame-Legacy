from RGame.SDL.Log import*

print("Started | Main\n")

# Imports

try:
    import MainScript
    import os
    os.system("color 00")
    mainScript = MainScript.MainScript()
    if not (mainScript.BeforeStop):
        mainScript.MainPhysics.End()
except RG_Exception as e:
    if not (e.Value is None):
        LogFatal(e.Message, e.Value)
    else: 
        LogFatal(e.Message)
except Exception as e:
    LogFatal(e.args[0])
    
input("\nFinished | Main (press enter to close window): ");
