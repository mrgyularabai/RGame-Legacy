print("Started | Main\n")

# Imports

try:
    import traceback
    import MainScript;
    mainScript = MainScript.MainScript()
except Exception as e:
    print(e, traceback.format_exc())

input("\nFinished | Main (press enter to close window): ");

