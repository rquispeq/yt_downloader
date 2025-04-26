import tkinter as tk
from tkinter import ttk
# from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLineEdit, QTableWidget, QTableWidgetItem, QCheckBox, QHBoxLayout, QHeaderView, QLabel
from PyQt5.QtCore import Qt, pyqtSignal
import PyQt5.QtWidgets as qt

class App(qt.QWidget):
    def __init__(self):
        # self.layout: qt.QVBoxLayout = qt.QVBoxLayout()
        super().__init__()
        self.list_download = []
        self.treeProcessed = []
        # self.input_url_value = tk.StringVar()
        self.set_screen()
        self.set_main_frame()
        self.set_input_frame()
        self.create_table_url_frame()
        self.create_table_url_processed_frame()

    def set_screen(self):
        width = 800
        height = 800
        self.setWindowTitle("Youtube Downloader")
        self.resize(width, height)

    def set_main_frame(self):
        self.layout = qt.QVBoxLayout() #type: qt.QVBoxLayout
        self.layout.setContentsMargins(20, 20, 20, 20)  # padding interno de 20px en todos los lados

        self.setLayout(self.layout)

    def set_input_frame(self):
        
        layout_url = qt.QVBoxLayout()
        url_layout = qt.QHBoxLayout()

        self.url_input = qt.QLineEdit()
        self.url_input.setPlaceholderText("Entry URL Youtube")

        add_url_btn = qt.QPushButton("Add url")
        add_url_btn.clicked.connect(self.add_url)

        label_url = qt.QLabel("URL:")

        url_layout.addWidget(label_url)
        url_layout.addWidget(self.url_input)
        url_layout.addWidget(add_url_btn)

        layout_url.addLayout(url_layout)
        self.layout.addLayout(layout_url)

    def create_table_url_frame(self):
        group_box = qt.QGroupBox("URL list")
        group_box.setMaximumHeight(400)

        self.table = self.create_table_url(type="list")

        # checkbox = qt.QCheckBox()
        # checkbox_widget = qt.QWidget()
        # checkbox_layout = qt.QHBoxLayout(checkbox_widget)
        # checkbox_layout.addWidget(checkbox)
        # checkbox_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # checkbox_layout.setContentsMargins(0,0,0,0)
        # table.setCellWidget(row, 0, checkbox_widget)

        # table.setItem(row, 1, qt.QTableWidgetItem("Titulo del video"))
        # table.setItem(row, 2, qt.QTableWidgetItem("https://"))

        layout = qt.QVBoxLayout()
        layout.addWidget(self.table)

        layout_buttons = qt.QHBoxLayout()
        btn_open_folder = qt.QPushButton("Abrir carpeta de descargas")
        btn_download_selected = qt.QPushButton("Descargar seleccionados")
        btn_clear_processed_url = qt.QPushButton("Limpiar urls procesadas")
        layout_buttons.addWidget(btn_open_folder)
        layout_buttons.addWidget(btn_download_selected)
        layout_buttons.addWidget(btn_clear_processed_url)

        layout.addLayout(layout_buttons)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)

    def create_table_url_processed_frame(self):
        group_box = qt.QGroupBox("URl processed")

        label1= qt.QLabel("label 1")

        layout = qt.QVBoxLayout()
        layout.addWidget(label1)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)

    def create_table_url(self, type):
        if type == "list":
            header = ("Selection", "Title", "URl code", "mp3","Skip Existed", "Resolution", "File Name")
        
        table = qt.QTableWidget()
        table.setRowCount(0)
        table.setColumnCount(len(header))
        table.setHorizontalHeaderLabels(header)

        return table


    def add_url(self):
        url = self.url_input.text().strip()
        self.create_record_url_list(url)
        if url:
            self.url_input.clear()

    def create_record_url_list(self, url):
        element = {
            "title": "Titulo",
            "url code": url,
            "resolution"  : "1080p",
            "Filename": url
        }

        self.list_download.append(element)
        row = self.table.rowCount()
        self.table.insertRow(row)

        # set value in simple cells
        self.table.setItem(row, 1, qt.QTableWidgetItem(element["title"]))
        self.table.setItem(row, 2, qt.QTableWidgetItem(element["url code"]))
        self.table.setItem(row, 5, qt.QTableWidgetItem(element["resolution"]))
        self.table.setItem(row, 6, qt.QTableWidgetItem(element["Filename"]))

        # set checkbox in cells
        cells_checkbox = (0,3,4)
        for pos in cells_checkbox:
            checkbox = qt.QCheckBox()
            if pos in (0,4):
                checkbox.setChecked(True)
            checkbox_widget = qt.QWidget()
            checkbox_layout = qt.QHBoxLayout(checkbox_widget)
            checkbox_layout.addWidget(checkbox)
            checkbox_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            checkbox_layout.setContentsMargins(0,0,0,0)
            self.table.setCellWidget(row, pos, checkbox_widget)
            
        combo_box = qt.QComboBox()
        combo_box.addItems(['Opcion 1', 'Opcion 2', 'Opcion 3'])

        self.table.setCellWidget(row, 5, combo_box)
