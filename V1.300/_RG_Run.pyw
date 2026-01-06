# Imports

try:
    import traceback
    import MainScript
    if __name__ == '__main__':
        mainScript = MainScript.MainScript()
        mainScript.MainPhysics.End();
except Exception as e:
    print(e, traceback.format_exc())


