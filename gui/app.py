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

        # table = qt.QTableWidget()
        # table.setRowCount(0)
        # table.setColumnCount(4)

        # table.setHorizontalHeaderLabels(["Selection", "Título","url","header"])

        # row = table.rowCount()
        # table.insertRow(row)

        table = self.create_table_url(type="list")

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
        layout.addWidget(table)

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
            header = ["Selection", "Title", "URl code", "mp3","Skip Existed", "Resolution", "File Name"]
        
        table = qt.QTableWidget()
        table.setRowCount(0)
        table.setColumnCount(len(header))
        table.setHorizontalHeaderLabels(header)
        row = table.rowCount()
        table.insertRow(row)

        return table


    def add_url(self):
        url = self.url_input.text().strip()
        if url:
            self.url_input.clear()


    # def render_element_list_download(self, url):
    #     self.list_download.append(
    #         {
    #             "url": url,
    #             "title": "Titulo video",
    #             "video_code": "video_code",
    #             "size": "4.5mb",
    #             "mp3": "none",
    #             "captions": any,

    #         }
    #     )

    #     for element in self.list_download:
    #         check_element_to_download = tk.IntVar()
    #         checkbox = tk.Checkbutton()
    #         self.tree_view_download.insert(
    #             "", tk.END, values=(element["title"], element["url"], element["size"], element["mp3"], element["captions"])
    #         )


    # def set_list_url_frame(self):
    #     self.labelUrlFrame = tk.LabelFrame(self.mainFrame, text="List urls", padx=10, pady=10, labelanchor="nw")
    #     self.labelUrlFrame.pack(padx=20, pady=20, expand=True)

    #     tableFrame = tk.Frame(self.labelUrlFrame)
    #     tableFrame.pack(fill="both")

    #     columns= ("Selection", "Title","Video Code", "Size", "mp3", "Captions")


    #     self.tree_view_download = ttk.Treeview(tableFrame, columns=columns, show="headings")

    #     # Setting columns name
    #     self.tree_view_download.heading("Selection", text="Selection")
    #     self.tree_view_download.heading("Title", text="Title")
    #     self.tree_view_download.heading("Video Code", text="Video Code")
    #     self.tree_view_download.heading("Size", text="Size")
    #     self.tree_view_download.heading("mp3", text="mp3")
    #     self.tree_view_download.heading("Captions", text="Captions")


    #     #Scrollbar
    #     scroll = ttk.Scrollbar(tableFrame, orient="vertical", command=self.tree_view_download.yview)
    #     self.tree_view_download.configure(yscrollcommand=scroll.set)

    #     scrollHorizontal = ttk.Scrollbar(tableFrame, orient="horizontal", command=self.tree_view_download.xview)
    #     self.tree_view_download.configure(xscrollcommand=scrollHorizontal.set)

    #     self.tree_view_download.grid(row=0, column=0, sticky="nsew")
    #     scroll.grid(row=0, column=1, sticky="ns")
    #     scrollHorizontal.grid(row=1, column=0, sticky="ew")

    #     # Expansión dinámica de celdas
    #     tableFrame.rowconfigure(0, weight=1)
    #     tableFrame.columnconfigure(0, weight=1)

    #     self.set_buttons_url_frame()

    # def set_buttons_url_frame(self):
    #     buttonsFrame = tk.Frame(self.labelUrlFrame)
    #     buttonsFrame.pack(fill="x")  # ocupa todo el ancho
    #     btnExplorer = tk.Button(buttonsFrame, text="Abrir Carpeta")
    #     btnExplorer.grid(row=1, column=0, padx=10, pady=10, sticky="nsew" )

    #     btnDownload = tk.Button(buttonsFrame, text="Descargar videos")
    #     btnDownload.grid(row=1, column=1, padx=10, pady=10, sticky="nsew" )

    #     btnCleanURL = tk.Button(buttonsFrame, text="Limpiar Url procesadas")
    #     btnCleanURL.grid(row=1, column=2, padx=10, pady=10, sticky="nsew" )

    #     buttonsFrame.columnconfigure((0,1,2), weight=1)

    # def set_processed_url_frame(self):
    #     labelFrame = tk.LabelFrame(self.mainFrame, text="Processed urls", padx=10, pady=10, labelanchor="nw")
    #     labelFrame.pack(padx=20, pady=20, fill= "both", expand=True)
    #     tableFrame = tk.Frame(labelFrame)
    #     tableFrame.pack(fill="both")

    #     columns= ("Selection", "Title","Video Code", "Size", "mp3", "Captions")

    #     tree = ttk.Treeview(tableFrame, columns=columns, show="headings")

    #     # Setting columns name
    #     tree.heading("Selection", text="Selection")
    #     tree.heading("Title", text="Title")
    #     tree.heading("Video Code", text="Video Code")
    #     tree.heading("Size", text="Size")
    #     tree.heading("mp3", text="mp3")
    #     tree.heading("Captions", text="Captions")
        

    #     #Setting rows
    #     # tree.insert("", tk.END, values=("Juan", 30, "juan@mail.com","asdasdasdasd","asdasdasdasda"))
    #     # tree.insert("", tk.END, values=("Ana", 25, "ana@mail.com","asdasdasdasd","asdasdasdasda"))

    #     #Scrollbar
    #     scroll = ttk.Scrollbar(tableFrame, orient="vertical", command=tree.yview)
    #     tree.configure(yscrollcommand=scroll.set)

    #     scrollHorizontal = ttk.Scrollbar(tableFrame, orient="horizontal", command=tree.xview)
    #     tree.configure(xscrollcommand=scrollHorizontal.set)

    #     tree.grid(row=0, column=0, sticky="nsew")
    #     scroll.grid(row=0, column=1, sticky="ns")
    #     scrollHorizontal.grid(row=1, column=0, sticky="ew")

    #     # Expansión dinámica de celdas
    #     tableFrame.rowconfigure(0, weight=1)
    #     tableFrame.columnconfigure(0, weight=1)


        
