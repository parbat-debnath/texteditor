from pathlib import Path
def save_file(text_content:str, file_path:Path):
    print(f"Saving text content into file path : {file_path}")
    try:
        file_path.write_text(text_content, encoding="utf-8")
    except TypeError:
        print("File is empty")

def setStoragePath():
    folder_path = Path("./content")
    folder_path.mkdir(parents=True, exist_ok=True)

    return folder_path