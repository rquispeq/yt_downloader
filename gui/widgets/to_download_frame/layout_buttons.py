import PyQt5.QtWidgets as qt
from PyQt5.QtCore import pyqtSignal
from threads.download_video_thread import DownloaderVideoThread
import os
from gui.widgets.yt_push_button import YTPushButton
class LayoutButtons(qt.QWidget):

    deleteSelectedsSignal = pyqtSignal()
    deleteUrlsProcessedSignal = pyqtSignal()

    table: qt.QTableWidget
    pathDownload: str
    downloaderThread: DownloaderVideoThread
    
    def __init__(self, table: qt.QTableWidget, pathDownload: str) -> None:
        super().__init__()
        self.table = table
        self.pathDownload = pathDownload
        layout_buttons = qt.QHBoxLayout()

        btn_open_folder = qt.QPushButton("Abrir carpeta de descargas")
        # btn_download_selected = qt.QPushButton("Descargar seleccionados")
        self.btn_download_selected: YTPushButton = YTPushButton("Descargar seleccionados")
        self.btn_clear_processed_url: YTPushButton = YTPushButton("Eliminar urls procesadas")
        self.btn_remove_selected: YTPushButton = YTPushButton("Eliminar seleccionados")

        #handlers
        btn_open_folder.clicked.connect(self.handle_open_folder)
        self.btn_download_selected.clicked.connect(self.handle_download)
        self.btn_remove_selected.clicked.connect(self.handle_delete_selecteds)
        self.btn_clear_processed_url.clicked.connect(self.handle_delete_processed)

        layout_buttons.addWidget(btn_open_folder)
        layout_buttons.addWidget(self.btn_download_selected)
        layout_buttons.addWidget(self.btn_clear_processed_url)
        layout_buttons.addWidget(self.btn_remove_selected)
        
        self.setLayout(layout_buttons)

    def handle_download(self):
        self.btn_download_selected.enableLoad("Descargando seleccionados")
        
        self.downloaderThread = DownloaderVideoThread(self.table, self.pathDownload)

        self.downloaderThread.video_loader.connect(self.video_loaded_download)

        self.downloaderThread.video_loader_signal.connect(self.table.changeStateRecord)

        self.downloaderThread.start()


    # receibe information from DownloaderThread
    def video_loaded_download(self, a: bool):
        print("videos descargado")
        self.btn_download_selected.disableLoad()

    def handle_open_folder(self):
        os.startfile(self.pathDownload)

    def handle_delete_selecteds(self):
        print("handle delete button clicked")
        self.deleteSelectedsSignal.emit()

    def handle_delete_processed(self):
        print("Eliminando urls proesadas")
        self.deleteUrlsProcessedSignal.emit()

