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
from gui.widgets.to_download_frame.layout_buttons import LayoutButtons
from gui.widgets.to_download_frame.to_download_frame import ToDownloadFrame
class App(qt.QMainWindow):

    list_download: dict[str, TableRecord]
    treeProcessed: list[TableRecord]
    # urlInputWidget: UrlInputWidget
    # table_to_download: TableToDownload
    path_download: str
    layout: qt.QVBoxLayout
    downloaderThread : DownloaderVideoThread 
    loeader_thread: VideoLoaderThread

    def __init__(self):
        super().__init__()
        self.list_download = {}
        self.treeProcessed = []
        self.path_download = "C:/Users/Oghma/Videos"

        central_widget = qt.QWidget()
        self.layout = qt.QVBoxLayout(central_widget)

        self.createMenu()

        self.set_screen()
        self.set_main_frame()
        self.set_input_frame()
        self.create_table_url_frame()
        self.connect_signals_url_input_to_table_frame()
        self.create_table_url_processed_frame()

        self.setCentralWidget(central_widget)

    def createMenu(self):
        menuBar: qt.QMenuBar = self.menuBar()
        fileMenu = menuBar.addMenu("Achivo") #type: ignore

        changePathAction = qt.QAction("Cambiar ubicación de descarga", self)
        changePathAction.triggered.connect(self.changeDownloadPath)
        fileMenu.addAction(changePathAction) #type: ignore

    def changeDownloadPath(self):
        newPath = qt.QFileDialog.getExistingDirectory(self, "Selecciona la carpeta de descarga")
        if newPath:
            self.path_download = newPath
            self.toDownloadFrame.setPathDownload(self.path_download)

    def set_screen(self):
        width = 1400
        height = 800
        self.setWindowTitle("Youtube Downloader")
        self.resize(width, height)

    def set_main_frame(self):
        # self.layout = qt.QVBoxLayout() #type: qt.QVBoxLayout
        self.layout.setContentsMargins(20, 20, 20, 20)  # padding interno de 20px en todos los lados

        # self.setLayout(self.layout)

        # centralWidget = qt.QWidget()
        # self.setCentralWidget(centralWidget)

    def set_input_frame(self):
        self.urlInputWidget = UrlInputWidget()
        self.layout.addWidget(self.urlInputWidget)

    def connect_signals_url_input_to_table_frame(self):
        self.urlInputWidget.video_loader_signal.connect(self.toDownloadFrame.on_load_video)

    def create_table_url_frame(self):
        self.toDownloadFrame = ToDownloadFrame(self.path_download)

        self.layout.addWidget(self.toDownloadFrame)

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

    # def handle_download(self):
    #     self.downloaderThread = DownloaderVideoThread(self.table_to_download, self.path_download)

    #     self.downloaderThread.video_loader.connect(self.video_loaded_download)

    #     self.downloaderThread.video_loader_signal.connect(self.table_to_download.changeStateRecord)

    #     self.downloaderThread.start()

    def handle_open_folder(self):
        os.startfile(self.path_download)

    def handle_delete_selecteds(self):
        self.table_to_download.delete_selecteds()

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
