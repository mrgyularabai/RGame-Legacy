#Accessing the Main files.
from RGame.MAIN import Main;

try:
    from MainScript import MainScript;
except:
    raise ImportError("Could not import MainScript form the file (Check that MainScript.py exists and if it has the class MainScript in it.)")

#Creating the MainScript.
MainScr = MainScript();

#Calling Main ( Starting the program ).
Main(MainScr);

#Exiting appropriately.
exit();