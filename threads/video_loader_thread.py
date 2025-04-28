from PyQt5.QtCore import QObject, QThread, pyqtSignal

class VideoLoaderThread(QThread):
    video_loader = pyqtSignal(object)

    def __init__(self, url):
        super().__init__()
        self.url = url

    def run(self):
        from pytubefix  import YouTube
        from core.youtube_downloader import YouTubeDownloader
        print("new thread")
        yt = YouTubeDownloader(self.url)
        # yt = YouTube(self.url)
        self.video_loader.emit(yt)