from PyQt5.QtCore import QThread, pyqtSignal
from core.youtube_downloader import YouTubeDownloader
from gui.widgets.table_to_download import TableToDownload
class DownloaderVideoThread(QThread):
    video_loader = pyqtSignal(object)
    video_loader_signal = pyqtSignal(int,str)

    def __init__(self, table: TableToDownload , path: str):
        super().__init__()
        # self.video = video
        self.table = table

    def run(self):
        print("new thread to download video")
        self.table.download(self.video_loader_signal)
        # self.video_loader.emit(True)