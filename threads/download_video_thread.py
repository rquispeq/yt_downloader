from PyQt5.QtCore import QThread, pyqtSignal
from core.youtube_downloader import YouTubeDownloader
class DownloaderVideoThread(QThread):
    video_loader = pyqtSignal(object)

    def __init__(self, video: YouTubeDownloader, path):
        super().__init__()
        self.video = video

    def run(self):
        from pytubefix  import YouTube
        from core.youtube_downloader import YouTubeDownloader
        print("new thread to download video")
        self.video.download_video(path,)
        # yt = YouTubeDownloader(self.video)
        self.video_loader.emit()