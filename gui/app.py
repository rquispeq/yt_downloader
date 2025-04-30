# from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLineEdit, QTableWidget, QTableWidgetItem, QCheckBox, QHBoxLayout, QHeaderView, QLabel
from PyQt5.QtCore import Qt, pyqtSignal
import PyQt5.QtWidgets as qt
from core.youtube_downloader import YouTubeDownloader
from threads.video_loader_thread import VideoLoaderThread
from gui.widgets.url_input_widget import UrlInputWidget
class App(qt.QWidget):
    def __init__(self):
        # self.layout: qt.QVBoxLayout = qt.QVBoxLayout()
        super().__init__()
        self.list_download = []
        self.treeProcessed = []
        self.set_screen()
        self.set_main_frame()
        self.set_input_frame()
        self.create_table_url_frame()
        self.create_table_url_processed_frame()

    def set_screen(self):
        width = 1000
        height = 800
        self.setWindowTitle("Youtube Downloader")
        self.resize(width, height)

    def set_main_frame(self):
        self.layout = qt.QVBoxLayout() #type: qt.QVBoxLayout
        self.layout.setContentsMargins(20, 20, 20, 20)  # padding interno de 20px en todos los lados

        self.setLayout(self.layout)

    def set_input_frame(self):
        self.urlInputWidget = UrlInputWidget(callback=self.add_url)
        self.layout.addWidget(self.urlInputWidget)

    def add_url(self):
        url = self.urlInputWidget.url_input.text().strip()
        if self.check_url_exists(url):
            print("URL found in list, skipped")
            return
        self.load_video(url)
        if url:
            self.urlInputWidget.url_input.clear()

    def check_url_exists(self,url):
        found_url = any(d["url"] == url for d in self.list_download)
        return found_url
    
    def load_video(self, url):
        print("loading video")
        self.loeader_thread = VideoLoaderThread(url)
        self.loeader_thread.video_loader.connect(self.video_loaded)
        self.loeader_thread.start()

    def video_loaded(self, video):
        print("video cargado")
        self.create_record_url_list(video)

    def create_record_url_list(self, video: YouTubeDownloader):
        element = {
            "title": video.get_title(),
            "url code": video.video_id,
            "Filename": video.get_title(),
            "url": video.url
        }

        self.list_download.append(element)
        row = self.table_to_download.rowCount()
        self.table_to_download.insertRow(row)

        # set value in simple cells
        title_text = qt.QTableWidgetItem(element["title"])
        flags = title_text.flags() & ~Qt.ItemFlag.ItemIsEditable
        title_text.setFlags(flags)
        self.table_to_download.setItem(row, 1, title_text)
        
        url_code_text = qt.QTableWidgetItem(element["url code"])
        flags = url_code_text.flags() & ~Qt.ItemFlag.ItemIsEditable
        url_code_text.setFlags(flags)
        self.table_to_download.setItem(row, 2, url_code_text)

        # self.table_to_download.setItem(row, 5, qt.QTableWidgetItem(element["resolution"]))
        self.table_to_download.setItem(row, 6, qt.QTableWidgetItem(element["Filename"]))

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

            checkbox_widget.checkbox = checkbox

            self.table_to_download.setCellWidget(row, pos, checkbox_widget)
            

        # Combobox in cell
        elements_combo_box = []
        for quality in video.get_streams():
            if quality.type == "video" and quality.subtype == "mp4" and "av01." in quality.video_codec:
                print(quality.itag,vars(quality))
                print("\n")
                element_video = {
                    "type" : quality.type,
                    "text_video" : f"{quality.resolution}/{quality.fps}fps {quality.subtype}"
                    # "text_video": "asd"
                }
                elements_combo_box.append(element_video)
        
        options = [item["text_video"] for item in elements_combo_box]
        combo_box = qt.QComboBox()
        combo_box.addItems(options)

        self.table_to_download.setCellWidget(row, 5, combo_box)

    def create_table_url_frame(self):
        group_box = qt.QGroupBox("URL list")
        group_box.setMaximumHeight(400)

        self.table_to_download = self.create_table_url(table_type="list")

        layout = qt.QVBoxLayout()
        layout.addWidget(self.table_to_download)

        layout_buttons = self.setLayoutButtons()
        layout.addLayout(layout_buttons)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)

    def create_table_url(self, table_type):
        if table_type == "list":
            header = ("Selection", "Title", "URl code", "mp3","Skip Existed", "Resolution", "File Name")
        if table_type == "downloaded":
            header = ("Title","URL code","mp3", "Resolution", "File Name","State")
        
        table = qt.QTableWidget()
        table.setRowCount(0)
        table.setColumnCount(len(header))
        table.setHorizontalHeaderLabels(header)

        return table

    def setLayoutButtons(self):
        layout_buttons = qt.QHBoxLayout()

        btn_open_folder = qt.QPushButton("Abrir carpeta de descargas")
        btn_download_selected = qt.QPushButton("Descargar seleccionados")
        btn_clear_processed_url = qt.QPushButton("Limpiar urls procesadas")

        #handle
        btn_download_selected.clicked.connect(self.handle_download)

        layout_buttons.addWidget(btn_open_folder)
        layout_buttons.addWidget(btn_download_selected)
        layout_buttons.addWidget(btn_clear_processed_url)
        return layout_buttons
    
    def handle_download(self):

        data = self.get_data_table(self.table_to_download)

    def get_data_table(self, table: qt.QTableWidget):
        rows_data = []

        row_count = self.table_to_download.rowCount()
        colum_count = self.table_to_download.columnCount()

        columns_name = [
            self.table_to_download.horizontalHeaderItem(col).text() #type: ignore
            for col in range(colum_count)
        ]

        for row in range(row_count):
            row_data = {}
            for col in range(colum_count):
                column_name = columns_name[col]
                print(column_name)
                cell = self.table_to_download.item(row,col)
                if cell: #if is Text
                    print("text cell:",cell.text())
                    value = cell.text()
                else: #if cell is a widget
                    cell = self.table_to_download.cellWidget(row,col)
                    if isinstance(cell,qt.QComboBox):
                        print("combobox")
                        print(cell.currentText())
                        value = cell.currentText()
                    elif hasattr(cell, "checkbox"):
                        print("checkbox")
                        print(cell.checkbox.isChecked())
                        value = cell.checkbox.isChecked()
                    else:
                        print("Cell in table doesn't have a valid instance")
                        value = None
                row_data[column_name] = value
                        
                print(type(cell))
            
            rows_data.append(row_data)
        
        print(rows_data)
        return rows_data

    def create_table_url_processed_frame(self):
        group_box = qt.QGroupBox("URl processed")
        group_box.setMaximumHeight(400)
        self.table_downloaded = self.create_table_url(table_type="downloaded")

        layout = qt.QVBoxLayout()
        layout.addWidget(self.table_downloaded)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)
