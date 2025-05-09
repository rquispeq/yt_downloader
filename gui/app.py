# from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLineEdit, QTableWidget, QTableWidgetItem, QCheckBox, QHBoxLayout, QHeaderView, QLabel
from PyQt5.QtCore import Qt, pyqtSignal
import PyQt5.QtWidgets as qt
from core.youtube_downloader import YouTubeDownloader
from threads.video_loader_thread import VideoLoaderThread
from gui.widgets.url_input_widget import UrlInputWidget
from gui.widgets.table_to_download import TableToDownload
from gui.models.TableRecord import TableRecord
class App(qt.QWidget):
    def __init__(self):
        super().__init__()
        self.list_download = {}
        self.treeProcessed = []
        self.path_download = "C:/Users/Oghma/Videos"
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

    # Posible migracion, para el widget UrlInputWidget
    def add_url(self):
        url = self.urlInputWidget.url_input.text().strip()
        if self.check_url_exists(url):
            print("URL found in list, skipped")
            return
        self.load_video(url)
        if url:
            self.urlInputWidget.url_input.clear()

    # Posible migracion, para el widget UrlInputWidget
    def check_url_exists(self,url):
        found_url = False
        for e in self.list_download:
            print("check url", e)
            # found_url = any(d["url"] == url for d in self.list_download)
            found_url = self.list_download[url]
        return found_url
    
    def load_video(self, url):
        print("loading video")
        self.loeader_thread = VideoLoaderThread(url)
        self.loeader_thread.video_loader.connect(self.video_loaded)
        self.loeader_thread.start()

    def video_loaded(self, video: YouTubeDownloader):
        print("video cargado")
        self.create_record_url_list(video)

    def create_record_url_list(self, video: YouTubeDownloader):
        tableRecord = TableRecord(
            selection=0,
            title=video.get_title(),
            urlCode=video.video_id,
            onlyMp3= 2,
            SkipExisted= 2,
            idTag=0,
            filename= video.get_title(),
            object=video
            )

        # print("streams", video.get_streams())
        self.list_download[video.video_id] = tableRecord
        self.table_to_download.add_row(tableRecord)

    def create_table_url_frame(self):
        group_box = qt.QGroupBox("URL list")
        group_box.setMaximumHeight(400)

        # self.table_to_download = self.create_table_url(table_type="list")
        layout = qt.QVBoxLayout()
        label_path = qt.QLabel("Download path: " + self.path_download)
        layout.addWidget(label_path)

        self.table_to_download = TableToDownload()
        layout.addWidget(self.table_to_download)

        layout_buttons = self.setLayoutButtons()
        layout.addLayout(layout_buttons)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)

    # almost deprecated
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
        btn_remove_selected = qt.QPushButton("Eliminar seleccionados")

        #handle
        btn_download_selected.clicked.connect(self.handle_download)

        layout_buttons.addWidget(btn_open_folder)
        layout_buttons.addWidget(btn_download_selected)
        layout_buttons.addWidget(btn_clear_processed_url)
        layout_buttons.addWidget(btn_remove_selected)
        return layout_buttons
    
    def handle_download(self):
        data = self.table_to_download.get_selected_rows()
        # print("list_download",self.list_download)
        print("selected rows to download", data)
        if len(data) == 0:
            print("nothing to download")

        for video in data:
            print(video)
            print("descargando", video.urlCode)
            # video_object= self.list_download[video.urlCode]["object"]
            # print("video instance", video_object)
            # self.video_loaded_download(video, video_object)
            video_object = video.object
            self.video_loaded_download(video, video_object)

    # def load_video_to_download(self, url):
    #     self.loeader_thread = VideoLoaderThread(url)
    #     self.loeader_thread.video_loader.connect(self.video_loaded_download)
    #     self.loeader_thread.start()

    def video_loaded_download(self, video: TableRecord, video_object: YouTubeDownloader):
        video_object.download_video(self.path_download, video.idTag)
        print("video descargado")

    def create_table_url_processed_frame(self):
        group_box = qt.QGroupBox("URl processed")
        group_box.setMaximumHeight(400)
        self.table_downloaded = self.create_table_url(table_type="downloaded")

        layout = qt.QVBoxLayout()
        layout.addWidget(self.table_downloaded)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)
