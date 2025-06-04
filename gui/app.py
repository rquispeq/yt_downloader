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
from utils.config_manager import ConfigManager
from pathlib import Path
class App(qt.QMainWindow):

    # list_download: dict[str, TableRecord] - DELETE
    # treeProcessed: list[TableRecord] - DELETE
    # urlInputWidget: UrlInputWidget
    # table_to_download: TableToDownload
    path_download: str
    layout: qt.QVBoxLayout
    downloaderThread : DownloaderVideoThread 
    loeader_thread: VideoLoaderThread
    musicMode: bool
    toggleMusicModeAction: qt.QAction

    def __init__(self):
        super().__init__()
        # self.list_download = {} - DELETE
        # self.treeProcessed = [] - DELETE
        self.default_path = str(Path.home() / "Downloads")
        self.musicMode = False
        self.toggleMusicModeAction = qt.QAction("Music Mode", self)
        self.config = ConfigManager()
        self.path_download = self.config.get("download_path", self.default_path)
        # self.config.set("download_path", self.path_download)

        central_widget = qt.QWidget()
        self.layout = qt.QVBoxLayout(central_widget)

        self.createMenu()

        self.set_screen()
        self.set_main_frame()
        self.set_input_frame()
        self.create_table_url_frame()
        self.connect_signals_url_input_to_table_frame()
        # self.create_table_url_processed_frame()
        self.setCentralWidget(central_widget)


    def createMenu(self):
        menuBar = self.menuBar()
        if menuBar: 
            # File Option
            fileMenu = menuBar.addMenu("Archivo") #type: ignore
            assert fileMenu is not None

            changePathAction = qt.QAction("Cambiar ubicación de descarga", self)
            changePathAction.triggered.connect(self.changeDownloadPath)
            fileMenu.addAction(changePathAction) #type: ignore

            # Musice Mode Option
            self.toggleMusicModeAction.setCheckable(True) # habilita la opcion de ser un check
            self.toggleMusicModeAction.setChecked(False)
            self.toggleMusicModeAction.triggered.connect(self.toggleMusicMode)
            fileMenu.addAction(self.toggleMusicModeAction)

    def changeDownloadPath(self):
        newPath = qt.QFileDialog.getExistingDirectory(self, "Selecciona la carpeta de descarga",directory=self.path_download)
        if newPath:
            self.path_download = newPath
            self.toDownloadFrame.setPathDownload(self.path_download)
            self.config.set("download_path", newPath)

    def toggleMusicMode(self):
        print("setting MusicMode state")
        self.musicMode = self.toggleMusicModeAction.isChecked()
        self.toDownloadFrame.musicModeSignal.emit(self.musicMode)

    def set_screen(self):
        width = 1400
        height = 600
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

    def handle_open_folder(self):
        os.startfile(self.path_download)

    def handle_delete_selecteds(self):
        self.table_to_download.delete_selecteds()

    def video_loaded_download(self, a: bool):
        print("videos descargado")

    def create_table_url_processed_frame(self):
        group_box = qt.QGroupBox("URl processed")
        group_box.setMaximumHeight(400)
        self.table_downloaded = self.create_table_url(table_type="downloaded")

        layout = qt.QVBoxLayout()
        layout.addWidget(self.table_downloaded)

        group_box.setLayout(layout)

        self.layout.addWidget(group_box)
