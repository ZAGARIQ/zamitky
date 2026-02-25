import json
import os
import sys

from PyQt5.QtWidgets import (
    QInputDialog, QApplication, QWidget, QPushButton, QLabel, QListWidget, QLineEdit,QTextEdit,QInputDialog,QHBoxLayout,QVBoxLayout)


if os.path.exists("notes.json"):
    with open("notes.json", "r", encoding="utf-8") as file:
        notes = json.load(file)
else:
    notes = {
        "Ласкаво просимо!": {
            "текст": "Це найкращій додаток для заміток у світі!",
            "теги": ["додаток", "інструкція"]
        }
    }





with open("notes.json","w", encoding="utf-8") as file:
    json.dump(notes, file, ensure_ascii=False, indent=2)

class SmartNotes(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Розумні Замітки")
        self.resize(900, 600)

        self.list_notes = QListWidget()
        self.list_notes_label = QLabel("Список Заміток")

        self.button_note_create = QPushButton("Створити Замітку")
        self.button_note_create.setStyleSheet("background-color: lime;\n"
                                              "border-radius: 10px;\n"
                                              "border: 3px solid;")

        self.button_note_del = QPushButton("Видалити Замітку")
        self.button_note_del.setStyleSheet("background-color: red;\n"
                                           "border-radius: 10px;\n"
                                           "border: 3px solid;")

        self.button_note_save = QPushButton("Зберігти Замітку")
        self.button_note_save.setStyleSheet("background-color: gold;\n"
                                           "border-radius: 10px;\n"
                                            "border: 3px solid;")

        self.field_tag = QLineEdit("")
        self.field_tag.setPlaceholderText("Введіть Тег...")
        self.field_text = QTextEdit()
        self.button_tag_add = QPushButton("Додати До Замітки")
        self.button_tag_add.setStyleSheet("background-color: lime;\n"
                                            "border-radius: 10px;\n"
                                            "border: 2px solid;")
        self.button_tag_del = QPushButton("Видалити З Замітки")
        self.button_tag_del.setStyleSheet("background-color: red;\n"
                                          "border-radius: 10px;\n"
                                          "border: 2px solid;")
        self.button_tag_search = QPushButton("Шукати Замітки За Тегом")
        self.button_tag_search.setStyleSheet("background-color: gold;\n"
                                             "border-radius: 10px;\n"
                                             "border: 2px solid;")
        self.list_tags = QListWidget()
        self.list_tags_label = QLabel("Список Тегів")

        self.layout_notes = QHBoxLayout()
        self.col_1 = QVBoxLayout()
        self.col_1.addWidget(self.field_text)

        self.col_2 = QVBoxLayout()
        self.col_2.addWidget(self.list_notes_label)
        self.col_2.addWidget(self.list_notes)
        self.row_1 = QHBoxLayout()
        self.row_1.addWidget(self.button_note_create)
        self.row_1.addWidget(self.button_note_del)
        self.row_2 = QHBoxLayout()
        self.row_2.addWidget(self.button_note_save)
        self.col_2.addLayout(self.row_1)
        self.col_2.addLayout(self.row_2)

        self.row_2 = QHBoxLayout()
        self.row_2.addWidget(self.list_notes_label)
        self.row_2.addWidget(self.list_notes)
        self.row_1 = QHBoxLayout()
        self.row_1.addWidget(self.button_note_save)
        self.col_2.addLayout(self.row_1)
        self.row_1.addLayout(self.row_2)

        self.col_2.addWidget(self.list_tags_label)
        self.col_2.addWidget(self.list_tags)
        self.col_2.addWidget(self.field_tag)
        self.row_3 = QVBoxLayout()
        self.row_3.addWidget(self.button_tag_add)
        self.row_3.addWidget(self.button_tag_del)
        self.row_4 = QHBoxLayout()
        self.row_4.addWidget(self.button_tag_search)
        self.col_2.addLayout(self.row_3)
        self.col_2.addLayout(self.row_4)

        self.layout_notes.addLayout(self.col_1, stretch=2)
        self.layout_notes.addLayout(self.col_2, stretch=1)
        self.setLayout(self.layout_notes)

        # self.button_note_create.clicked.connect(self.add_note)
        # self.list_notes.itemClicked.connect(self.show_note)
        # self.button_save.clicked.connect(self.save_note)
        # self.button_del.clicked.connect(self.delete_note)
        # self.button_tag_add.clicked.connect(self.add_tag)
        # self.button_tag_del.clicked.connect(self.del_tag)
        # self.button_tag_search.clicked.connect(self.search_tag)

        def add_note(self):
            note_name, ok = QInputDialog.getText(notes_window, "Додати Замітку" "Назва Замітки")
            if ok and note_name != "":
                notes[note_name] = {"Текст":"","теги": []}
                self.list_notes.addItem(note_name)
                self.list.notes.addItems(notes[note_name]["теги"])
                print(notes)
        def save_note(self)
            if self.list.notes.selectedItems
            key = self.list.notes.selectedItems()[0].text
            notes[key]['tekst'] = self.field_text.toPlainText()
            with open ("notes.json", "w", encoding="utf-8") as file:
                json.dump(notes, file, sort_keys=True, indent=2, ensure_ascii=False)





if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    notes_window = SmartNotes()
    notes_window.show()
    # notes_window.viev_notes()
    sys.exit(app.exec_())
