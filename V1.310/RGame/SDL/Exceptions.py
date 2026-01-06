
from typing import Any


def CheckInput(value, functionName:str, argumentName, types:type | list[type], default = None , condonation:bool = None):
    
    if (value is None):
        value = default
        return
    if type(types) is list :
        if not (type(value) in types):
            raise RG_TypeError(fontType ,
                                f" '{value.__class__.__name__}' must have a string as the argument 'fontType' (third argument).")
    elif not (fontType in font.families()):
        raise RG_ValueError(fontType,
                        " 'RG_App_Label' the argument 'fontType' (third argument) must be a font that exists.")
    pass


class RG_Exception(Exception):
    
    Message:str = None
    
    def __init__(self, message = None) -> None:
        self.Message = message
        pass
    
    pass


class RG_Warning(RG_Exception):
    
    
    pass

class RG_Error(RG_Exception):
    
    Message:str = "An error has ocurred."
    Value = None
    
    def __init__(self, value = None, message = None) -> None:
        self.Message = message
        self.Value = value
        pass
    
    pass

class RG_TypeError(TypeError,RG_Exception):
    Message:str = "An error has ocurred."
    Value = None
    
    def __init__(self, value = None, message = None) -> None:
        self.Message = message
        self.Value = value
        pass
    pass

class RG_ValueError(ValueError,RG_Exception):
    Message:str = "An error has ocurred."
    Value = None
    
    def __init__(self, value = None, message = None) -> None:
        self.Message = message
        self.Value = value
        pass
    pass

class RG_AccessWarining(ValueError,RG_Exception):
    Message:str = "An error has ocurred."
    Value = None
    
    def __init__(self, value = None, message = None) -> None:
        self.Message = message
        self.Value = value
        pass
    pass

class RG_FileExistsError(FileExistsError,RG_Exception):
    Message:str = "An error has ocurred."
    Value = None
    
    def __init__(self, value = None, message = None) -> None:
        self.Message = message
        self.Value = value
        pass
    pass