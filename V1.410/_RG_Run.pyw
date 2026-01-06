from RGame.SDL.Log import*


# Imports
def Main():
    try:
        print("Started | Main\n")
        import MainScript
        mainScript = MainScript.MainScript()
        if not (mainScript.BeforeStop):
            mainScript.MainPhysics.End()
    except RG_Exception as e:
        if not (e.Value is None):
            LogFatal(e.Message, e.Value)
        else: 
            LogFatal(e.Message)
    except Exception as e:
        if(len(e.args)>0):
            LogFatal(e.args[0])
    
if __name__ == '__main__':
    import os
    os.system("color 00")
    Main()
    input("\nFinished | Main (press enter to close window): ");


