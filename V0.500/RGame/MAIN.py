from .MainWindow import*;

MainWindow:RG_MainWindow = RG_MainWindow(None);

def Main(MainScr):
    MainWindow = RG_MainWindow(MainScr);
    try:
        MainScr.Main(MainWindow );
    except Exception as e:
        print("Failed to complete MainScript Main:")
        print(e)
        input("Press enter to close: ");
        raise e;
    MainWindow.Start();
    pass;


