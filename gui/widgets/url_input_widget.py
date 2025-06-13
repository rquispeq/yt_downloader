import PyQt5.QtWidgets as qt
from PyQt5.QtWidgets import QSizePolicy
from PyQt5.QtCore import pyqtSignal
from threads.video_loader_thread import VideoLoaderThread
from core.youtube_downloader import YouTubeDownloader
from gui.widgets.yt_push_button import YTPushButton
class UrlInputWidget(qt.QWidget):

    video_loader_signal = pyqtSignal(object)
    
    def __init__(self):
        super().__init__()
        layout_url = qt.QVBoxLayout()

        url_layout = qt.QHBoxLayout()

        self.url_input = qt.QLineEdit()
        self.url_input.setPlaceholderText("Entry URL Youtube")

        self.add_url_btn: YTPushButton = YTPushButton("Add url")
        self.add_url_btn.clicked.connect(self.add_url)

        label_url = qt.QLabel("URL:")

        url_layout.addWidget(label_url)
        url_layout.addWidget(self.url_input)
        url_layout.addWidget(self.add_url_btn)

        layout_url.addLayout(url_layout)

        self.setLayout(layout_url)
        self.setSizePolicy(qt.QSizePolicy.Expanding, qt.QSizePolicy.Fixed) #type: ignore

    def add_url(self):
        self.add_url_btn.enableLoad("Agregando")

        url = self.url_input.text().strip()
        self.load_video(url)
        if url:
            self.url_input.clear()

    def load_video(self, url: str):
        print("loading video")
        self.loader_thread = VideoLoaderThread(url)
        self.loader_thread.video_loader.connect(self.video_loaded)
        self.loader_thread.finishProcessSignal.connect(self.processFinished)
        self.loader_thread.start()

    def video_loaded(self, video: YouTubeDownloader):
        print("video cargado")
        self.video_loader_signal.emit(video)

    def processFinished(self, state: bool):
        self.add_url_btn.disableLoad()


