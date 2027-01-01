import sys
from pathlib import Path
from PySide6.QtWidgets import *
import storage as store
import config as conf


app = QApplication()
app.setStyleSheet(conf.style_path.read_text(encoding="utf-8"))

window = QWidget()
window.setWindowTitle("Text Editor")
window.setMinimumSize(900, 800)
window.resize(1200, 800)


# LAYOUTS
main_layout = QHBoxLayout()
main_layout.setObjectName("main-layout")
main_layout.setContentsMargins(50, 50, 50, 50)
left_pannel_layout = QVBoxLayout()
right_pannel_layout = QVBoxLayout()
op_nav_layout = QVBoxLayout()
header_layout = QHBoxLayout()
recent_files_layout = QVBoxLayout()
text_area_layout = QVBoxLayout()



# WIDGETS
create_new_btn = QPushButton("Create New")
save_btn = QPushButton("Save")
save_as_btn = QPushButton("Save As")
open_btn = QPushButton("Open")

filename_label = QLabel(conf.current_file_name)
filename_label.setObjectName("filename_label")
filename_label.setContentsMargins(0, 0, 0, 30)

text_area = QPlainTextEdit()
text_area.setPlaceholderText("Start writing ...")
text_area.setObjectName("text-area")

# Adding widgets to their respective layouts
op_nav_layout.addWidget(create_new_btn)
op_nav_layout.addWidget(save_btn)
op_nav_layout.addWidget(save_as_btn)
op_nav_layout.addWidget(open_btn)
header_layout.addWidget(filename_label)
text_area_layout.addWidget(text_area)

# Setting up layouts
left_pannel_layout.addLayout(op_nav_layout)
left_pannel_layout.addLayout(recent_files_layout)
left_pannel_layout.setContentsMargins(0, 0, 0, 0)
left_pannel_layout.addStretch()
right_pannel_layout.addLayout(header_layout)
right_pannel_layout.addLayout(text_area_layout)
right_pannel_layout.setContentsMargins(50, 0, 0, 0)
main_layout.addLayout(left_pannel_layout, stretch=2)
main_layout.addLayout(right_pannel_layout, stretch=8)
window.setLayout(main_layout)


# Moduler functions
def start_window():
    window.show()
    sys.exit(app.exec())

def getTextContent():
    return text_area.toPlainText()

def track_text_change():
    file_path = conf.getCurrentFilePath()
    if not file_path:
        return

    try:
        file_content = Path(file_path).read_text(encoding="utf-8").replace("\r\n", "\n")
    except OSError:
        return

    filename = Path(file_path).name
    curr_content = text_area.toPlainText()
    filename_label.setText(f"{filename}*" if curr_content != file_content else filename)


def create_new():
    content = text_area.toPlainText()
    current_path = conf.getCurrentFilePath()

    is_dirty = False
    if not current_path:
        is_dirty = bool(content)
    else:
        try:
            disk_content = current_path.read_text(encoding="utf-8").replace("\r\n", "\n")
            is_dirty = disk_content != content
        except IsADirectoryError:
            print("Directory error occurred")
            return
        except OSError as e:
            print(f"Could not read file: {e}")
            is_dirty = bool(content)

    if is_dirty:
        reply = QMessageBox.question(
            window,
            "Save Changes",
            "Save before creating new?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No
            | QMessageBox.StandardButton.Cancel,
            QMessageBox.StandardButton.Yes,
        )

        if reply == QMessageBox.StandardButton.Cancel:
            return
        if reply == QMessageBox.StandardButton.Yes:
            if not saveTextFile():  # return True if saved, False if cancelled
                return

    text_area.clear()
    conf.setCurrentFileName("untitled.txt")
    conf.setCurrentFilePath(None)
    filename_label.setText("untitled.txt")

def saveTextFile() -> bool:
    print("Save button clicked")

    current_path = conf.getCurrentFilePath()
    if not current_path:
        file_path, _ = QFileDialog.getSaveFileName(
            window,
            "Save as .txt",
            str(conf.getDefaultStoreLocation() / conf.getCurrentFileName()),
            "Text file (*.txt)",
        )
        if not file_path:
            return False

        current_path = Path(file_path)
        conf.setCurrentFilePath(current_path)
        conf.setCurrentFileName(current_path.name)
        filename_label.setText(current_path.name)

    store.save_file(text_area.toPlainText(), Path(current_path))
    filename_label.setText(Path(current_path).name)
    return True

def saveAllFile() -> bool:
    print("Save As button clicked")

    start_path = conf.getCurrentFilePath()
    initial_target = (
        str(start_path)
        if start_path
        else str(conf.getDefaultStoreLocation() / conf.getCurrentFileName())
    )

    file_path, _ = QFileDialog.getSaveFileName(
        window,
        "Save as",
        initial_target,
        "Text file (*.txt);;Markdown File (*.md);;C File (*.c);;C++ File (*.cpp);;"
        "Python File (*.py);;HTML File (*.html);;JavaScript File (*.js);;"
        "CSS File (*.css);;Assembly File (*.asm);;All Files (*)",
    )
    if not file_path:
        return False

    target = Path(file_path)
    conf.setCurrentFilePath(target)
    conf.setCurrentFileName(target.name)
    filename_label.setText(target.name)

    store.save_file(text_area.toPlainText(), target)
    return True

def open():
    print("Open button clicked")
    
    file_path, _ = QFileDialog.getOpenFileName(
        window,
        "Open file",
        str(conf.getDefaultStoreLocation() / conf.getCurrentFileName()),
        "All Files (*);;Text file (*.txt);;Markdown File(*.md);;C File (*.c);;C++ File (*.cpp);;Python File (*.py);;html File (*.html);;Java Script File (*.js);;CSS File (*.css);;Assembly File (*.asm)",
    )
    
    print(f"File path selected : {str(file_path)}")
    
    if not file_path: return None
    
    content = store.load_file(file_path)

    text_area.setPlainText(content)

    filename = Path(file_path).name
    conf.setCurrentFilePath(Path(file_path))
    conf.setCurrentFileName(filename)
    filename_label.setText(filename)


create_new_btn.clicked.connect(create_new)
save_btn.clicked.connect(saveTextFile)
save_as_btn.clicked.connect(saveAllFile)
open_btn.clicked.connect(open)
text_area.textChanged.connect(track_text_change)