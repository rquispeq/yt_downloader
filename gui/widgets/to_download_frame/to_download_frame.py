import PyQt5.QtWidgets as qt
from gui.widgets.table_to_download import TableToDownload
from gui.widgets.to_download_frame.layout_buttons import LayoutButtons
from PyQt5.QtCore import pyqtSignal
class ToDownloadFrame(qt.QWidget):

    musicModeSignal = pyqtSignal(bool)

    # table_to_download: TableToDownload
    # widgetButtons: LayoutButtons
    pathDownload: str
    
    def __init__(self, pathDownload: str) -> None:
        super().__init__()

        self.pathDownload = pathDownload
        
        superLayout = qt.QHBoxLayout()
        groupBox = qt.QGroupBox("Url list")
        groupBox.setMaximumHeight(400)

        layout = qt.QVBoxLayout()
        self.labelPath = qt.QLabel("Download path: "+self.pathDownload)
        layout.addWidget(self.labelPath)

        self.table_to_download = TableToDownload(self.pathDownload)
        layout.addWidget(self.table_to_download)

        self.widgetButtons = LayoutButtons(self.table_to_download, self.pathDownload)
        layout.addWidget(self.widgetButtons)

        self.connect_signals_buttons_to_table()
        self.connect_signal_to_table()

        groupBox.setLayout(layout)
        superLayout.addWidget(groupBox)

        self.setLayout(superLayout)


    #method that is called by a Signal in class App
    def on_load_video(self, video):
        print("metodo dentro de download frame")
        print("video", video)
        if self.check_url_exists(video.url):
            print("URL found in list, skipped")
            return
        self.table_to_download.createRecord(video)


    def check_url_exists(self,url: str) -> bool:
        return self.table_to_download.exist_row_by_url(url)

    def connect_signals_buttons_to_table(self):
        self.widgetButtons.deleteSelectedsSignal.connect(self.table_to_download.on_delete_selecteds)
        self.widgetButtons.deleteUrlsProcessedSignal.connect(self.table_to_download.on_delete_url_processed)

    def setPathDownload(self, newPath: str):
        self.pathDownload = newPath
        self.table_to_download.setPathDownload(self.pathDownload)
        self.labelPath.setText(self.pathDownload)

    def connect_signal_to_table(self):
        self.musicModeSignal.connect(self.table_to_download.musicMode)
        # self.defaultResolutionSignal.connect(self.table_to_download.setDefaultResolutionVideo)

    # SignalListener
    def updateResolutions(self, value: str):
        self.table_to_download.setDefaultResolutionVideo(value)