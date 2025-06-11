# from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLineEdit, QTableWidget, QTableWidgetItem, QCheckBox, QHBoxLayout, QHeaderView, QLabel
import os
from PyQt5.QtCore import Qt, pyqtSignal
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
from utils.constants import DEFAULT_RESOLUTION
class App(qt.QMainWindow):

    changeDefaultResolutionSignal = pyqtSignal(str)

    # urlInputWidget: UrlInputWidget
    # table_to_download: TableToDownload
    path_download: str
    layout: qt.QVBoxLayout
    downloaderThread : DownloaderVideoThread 
    loeader_thread: VideoLoaderThread
    musicMode: bool
    toggleMusicModeAction: qt.QAction
    defaultResolutionVideo: str

    def __init__(self):
        super().__init__()
        self.default_path = str(Path.home() / "Downloads")
        self.musicMode = False

        self.changePathAction = qt.QAction("Cambiar ubicación de descarga", self)
        self.toggleMusicModeAction = qt.QAction("Music Mode", self)
        self.defaultResolutionMenu = qt.QMenu("Resolución por defecto",self)

        self.config = ConfigManager()

        #getting saved download path or as default: default_path
        self.path_download = self.config.get("download_path", self.default_path)
        self.defaultResolutionVideo = self.config.get("default_resolution_video", DEFAULT_RESOLUTION)

        central_widget = qt.QWidget()
        self.layout = qt.QVBoxLayout(central_widget)

        self.createMenu()

        self.set_screen()
        self.set_main_frame()
        self.set_input_frame()
        self.create_table_url_frame()
        self.connect_signals_url_input_to_table_frame()
        self.connect_signals_to_table_frame()
        self.setCentralWidget(central_widget)


    def createMenu(self):
        menuBar = self.menuBar()
        if menuBar: 
            # File Option
            fileMenu = menuBar.addMenu("Archivo") #type: ignore
            assert fileMenu is not None

            self.changePathAction.triggered.connect(self.changeDownloadPath)
            fileMenu.addAction(self.changePathAction) #type: ignore

            # Musice Mode Option
            self.toggleMusicModeAction.setCheckable(True) # habilita la opcion de ser un check
            self.toggleMusicModeAction.setChecked(False)
            self.toggleMusicModeAction.triggered.connect(self.toggleMusicMode)
            fileMenu.addAction(self.toggleMusicModeAction)

            fileMenu.addMenu(self.defaultResolutionMenu)

            self.renderDefaultResolutionOption()

    def renderDefaultResolutionOption(self):
        self.resolution_group = qt.QActionGroup(self)
        self.resolution_group.setExclusive(True)

        self.acciones_res: list[qt.QAction] = []

        resolutions = [
            (DEFAULT_RESOLUTION,"Automática"),
            ("2160p","2160p (4K)"),
            ("1440p","1440p (2K)"),
            ("1080p","1080p (Full HD)"),
            ("720p","720p (4K)"),
            ("480p","480p (SD)"),
            ("360p","360p (SD)"),
            ("240p","240p (SD)")
        ]

        for value, text in resolutions:

            #create option and set as checkable
            action = qt.QAction(text, self)
            action.setCheckable(True)
            action.setData(value)

            #connection when is clicked
            action.triggered.connect(self.resolution_selected)

            # adding option to group so it can work with exclusive logic
            self.resolution_group.addAction(action)

            # adding option to the menu so it can be visible for the user
            self.defaultResolutionMenu.addAction(action)

            self.acciones_res.append(action)

            if action.data() == self.defaultResolutionVideo:
                action.setChecked(True)


    def resolution_selected(self):
        #Deshabilita todas las opciones que no sean la elegida
        for action in self.acciones_res:
            if action != self.sender():
                action.setChecked(False)

        # get the selected value
        sender = self.sender()
        if sender:
            value = sender.data() #type: ignore

        if value:
            #emite la nueva opcion para que la tabla se configure see: connect_signals_to_table_frame()
            self.changeDefaultResolutionSignal.emit(value)
            self.defaultResolutionVideo = value
            #save in config
            self.config.set("default_resolution_video", value)

        print("resolucion seleccionada: ", value)

    def connect_signals_to_table_frame(self):
        self.changeDefaultResolutionSignal.connect(self.toDownloadFrame.updateResolutions)
        self.changeDefaultResolutionSignal.emit(self.defaultResolutionVideo)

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
        self.layout.setContentsMargins(20, 20, 20, 20)  # padding interno de 20px en todos los lados

    def set_input_frame(self):
        self.urlInputWidget = UrlInputWidget()
        self.layout.addWidget(self.urlInputWidget)

    def connect_signals_url_input_to_table_frame(self):
        self.urlInputWidget.video_loader_signal.connect(self.toDownloadFrame.on_load_video)

    def create_table_url_frame(self):
        self.toDownloadFrame = ToDownloadFrame(self.path_download)

        self.layout.addWidget(self.toDownloadFrame)

    # almost deprecated
    # def create_table_url(self, table_type: str) -> qt.QTableWidget:
    #     if table_type == "list":
    #         header = ("Selection", "Title", "URl code", "mp3","Skip Existed", "Resolution", "File Name")
    #     if table_type == "downloaded":
    #         header = ("Title","URL code","mp3", "Resolution", "File Name","State")
        
    #     table = qt.QTableWidget()
    #     table.setRowCount(0)
    #     table.setColumnCount(len(header))
    #     table.setHorizontalHeaderLabels(header)

    #     return table

    # def handle_open_folder(self):
    #     os.startfile(self.path_download)

    # def handle_delete_selecteds(self):
    #     self.table_to_download.delete_selecteds()

    # def video_loaded_download(self, a: bool):
    #     print("videos descargado")

    # def create_table_url_processed_frame(self):
    #     group_box = qt.QGroupBox("URl processed")
    #     group_box.setMaximumHeight(400)
    #     self.table_downloaded = self.create_table_url(table_type="downloaded")

    #     layout = qt.QVBoxLayout()
    #     layout.addWidget(self.table_downloaded)

    #     group_box.setLayout(layout)

    #     self.layout.addWidget(group_box)
