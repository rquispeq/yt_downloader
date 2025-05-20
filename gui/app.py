# from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLineEdit, QTableWidget, QTableWidgetItem, QCheckBox, QHBoxLayout, QHeaderView, QLabel
import os
import re
import unicodedata
# from PyQt5.QtCore import Qt, pyqtSignal
import PyQt5.QtWidgets as qt
from core.youtube_downloader import YouTubeDownloader
from threads.video_loader_thread import VideoLoaderThread
from threads.download_video_thread import DownloaderVideoThread
from gui.widgets.url_input_widget import UrlInputWidget
from gui.widgets.table_to_download import TableToDownload
from gui.models.table_record import TableRecord
class App(qt.QWidget):

    list_download: dict[str, TableRecord]
    treeProcessed: list[TableRecord]
    urlInputWidget: UrlInputWidget
    table_to_download: TableToDownload
    path_download: str
    layout: qt.QVBoxLayout
    downloaderThread : DownloaderVideoThread 
    loeader_thread: VideoLoaderThread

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

        # TODO: delete this comment
        # if self.check_url_exists(url):
        #     print("URL found in list, skipped")
        #     return
        self.load_video(url)
        if url:
            self.urlInputWidget.url_input.clear()

    # Posible migracion, para el widget UrlInputWidget
    def check_url_exists(self,url: str) -> bool:
        return self.table_to_download.exist_row_by_url(url)
    
    def load_video(self, url: str):
        print("loading video")
        self.loeader_thread = VideoLoaderThread(url)
        self.loeader_thread.video_loader.connect(self.video_loaded)
        self.loeader_thread.start()

    def video_loaded(self, video: YouTubeDownloader):
        print("video cargado")
        if self.check_url_exists(video.url):
            print("URL found in list, skipped")
            return
        self.create_record_url_list(video)

    def create_record_url_list(self, video: YouTubeDownloader):

        filename =  self.safe_filename(video.get_title())
        tableRecord = TableRecord(
            selection=2,
            title=video.get_title(),
            urlCode=video.video_id,
            url = video.url,
            onlyMp3= 0,
            skipExisted= 2,
            idTag=0,
            filename= filename,
            object=video
            )

        # print("streams", video.get_streams())
        self.list_download[video.video_id] = tableRecord
        self.table_to_download.add_row(tableRecord)

    def safe_filename(self,title: str) -> str:

        # Normalizar
        name = unicodedata.normalize("NFKD", title)

        # Eliminar caracteres prohibidos
        name = re.sub(r'[<>:"/\\|?*]', '_', name)

        # Limpiar espacios y puntos al final
        name = name.strip().rstrip('.')

        # Evitar nombres reservados
        reserved = {"CON", "PRN", "AUX", "NUL"} | {f"COM{i}" for i in range(1,10)} | {f"LPT{i}" for i in range(1,10)}
        if name.upper() in reserved:
            name = f"_{name}"

        # Limitar longitud
        max_length = 100
        if len(name) > max_length:
            name = name[:max_length]

        return f"{name}"

    def create_table_url_frame(self):
        group_box = qt.QGroupBox("URL list")
        group_box.setMaximumHeight(400)

        # self.table_to_download = self.create_table_url(table_type="list")
        layout = qt.QVBoxLayout()
        label_path = qt.QLabel("Download path: " + self.path_download)
        layout.addWidget(label_path)

        self.table_to_download = TableToDownload(self.path_download)
        layout.addWidget(self.table_to_download)

        layout_buttons = self.setLayoutButtons()
        layout.addLayout(layout_buttons)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)

    # almost deprecated
    def create_table_url(self, table_type: str) -> qt.QTableWidget:
        if table_type == "list":
            header = ("Selection", "Title", "URl code", "mp3","Skip Existed", "Resolution", "File Name")
        if table_type == "downloaded":
            header = ("Title","URL code","mp3", "Resolution", "File Name","State")
        
        table = qt.QTableWidget()
        table.setRowCount(0)
        table.setColumnCount(len(header))
        table.setHorizontalHeaderLabels(header)

        return table

    def setLayoutButtons(self) -> qt.QHBoxLayout:
        layout_buttons = qt.QHBoxLayout()

        btn_open_folder = qt.QPushButton("Abrir carpeta de descargas")
        btn_download_selected = qt.QPushButton("Descargar seleccionados")
        btn_clear_processed_url = qt.QPushButton("Limpiar urls procesadas")
        btn_remove_selected = qt.QPushButton("Eliminar seleccionados")

        #handlers
        btn_download_selected.clicked.connect(self.handle_download)
        btn_open_folder.clicked.connect(self.handle_open_folder)
        btn_remove_selected.clicked.connect(self.handle_delete_selecteds)

        layout_buttons.addWidget(btn_open_folder)
        layout_buttons.addWidget(btn_download_selected)
        layout_buttons.addWidget(btn_clear_processed_url)
        layout_buttons.addWidget(btn_remove_selected)
        return layout_buttons
    
    def handle_download(self):
        self.downloaderThread = DownloaderVideoThread(self.table_to_download, self.path_download)

        self.downloaderThread.video_loader.connect(self.video_loaded_download)

        self.downloaderThread.start()
        # data = self.table_to_download.download()
        
        # print("list_download",self.list_download)
        # print("selected rows to download", data)
        # if len(data) == 0:
        #     print("nothing to download")

        # for video in data.values():
        #     print(video)
        #     print("descargando", video.url)
        #     # self.video_loaded_download(video, video_object)
        #     video_object = video.downloader
        #     self.video_loaded_download(video, video_object)

    def handle_open_folder(self):
        os.startfile(self.path_download)

    def handle_delete_selecteds(self):
        self.table_to_download.delete_selecteds()

    # def load_video_to_download(self, url):
    #     self.loeader_thread = VideoLoaderThread(url)
    #     self.loeader_thread.video_loader.connect(self.video_loaded_download)
    #     self.loeader_thread.start()

    def video_loaded_download(self, a: bool):
        # video_object.download_video(self.path_download, video.idTag)
        # video.download(self.path_download)
        print("videos descargado")

    def create_table_url_processed_frame(self):
        group_box = qt.QGroupBox("URl processed")
        group_box.setMaximumHeight(400)
        self.table_downloaded = self.create_table_url(table_type="downloaded")

        layout = qt.QVBoxLayout()
        layout.addWidget(self.table_downloaded)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)
