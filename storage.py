from pathlib import Path
import config as conf
import layout

def initStoragePath():
    folder_path = Path("./content")
    folder_path.mkdir(parents=True, exist_ok=True)

    conf.setStoragePath(folder_path)

# Saves current file being edited
def save_file(text_content:str, file_path:Path):
    
    if not text_content or text_content == "": return

    print(f"Saving text content into file path : {file_path}")
    
    try:
        file_path.write_text(text_content, encoding="utf-8")
    except TypeError:
        print("File is empty")

def load_file(file_path:Path):
    text_content = Path(file_path).read_text(encoding="utf-8")
    return text_content
