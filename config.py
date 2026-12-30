import storage
from pathlib import Path

style_path = Path(__file__).parent / "style.qss"
current_file_path = ""
current_file_name = "untitled.txt"

store_location = storage.setStoragePath()

def getCurrentFilePath():
    return current_file_path

def getCurrentFileName():
    return current_file_name