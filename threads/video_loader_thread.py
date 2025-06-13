from PyQt5.QtCore import QObject, QThread, pyqtSignal
from pytubefix  import YouTube, Playlist
from core.youtube_downloader import YouTubeDownloader

class VideoLoaderThread(QThread):
    video_loader = pyqtSignal(object)
    finishProcessSignal = pyqtSignal(bool)

    def __init__(self, url: str):
        super().__init__()
        self.url = url

    def run(self):
        print("new thread")
        try: 
            if "playlist" in self.url.lower():
                    playlist = Playlist(self.url)
                    for video in playlist.videos:
                        yt = YouTubeDownloader(video)
                        self.video_loader.emit(yt)
            else:
                    video = YouTube(self.url)
                    yt = YouTubeDownloader(video)
                    self.video_loader.emit(yt)
        except Exception as e:
            print("Error de carga de video pytubefix")
            self.video_loader.emit(None)
            
        self.finishProcessSignal.emit(True)