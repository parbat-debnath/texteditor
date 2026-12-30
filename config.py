from pathlib import Path

style_path = Path(__file__).parent / "style.qss"
current_file_path = None
current_file_name = "untitled.txt"

store_location = None

def setStoragePath(path:Path | None):
    global store_location
    store_location = path

def getCurrentFilePath():
    return current_file_path

def setCurrentFilePath(path:Path | None):
    global current_file_path
    current_file_path = path

def getCurrentFileName():
    global current_file_name
    return current_file_name

def setCurrentFileName(name:str):
    global current_file_name
    current_file_name = name

def getDefaultStoreLocation():
    return store_location