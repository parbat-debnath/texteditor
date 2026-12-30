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

text_area = QPlainTextEdit()
text_area.setPlaceholderText("Start writing ...")

left_pannel_layout.addLayout(op_nav_layout)
left_pannel_layout.addLayout(recent_files_layout)
right_pannel_layout.addLayout(header_layout)
right_pannel_layout.addLayout(text_area_layout)
main_layout.addLayout(left_pannel_layout)
main_layout.addLayout(right_pannel_layout)

op_nav_layout.addWidget(create_new_btn)
op_nav_layout.addWidget(save_btn)
op_nav_layout.addWidget(save_as_btn)
op_nav_layout.addWidget(open_btn)

header_layout.addWidget(filename_label)
text_area_layout.addWidget(text_area)




window.setLayout(main_layout)

def start_window():
    window.show()
    sys.exit(app.exec())

def getTextContent():
    return text_area.toPlainText()