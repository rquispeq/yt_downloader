import PyQt5.QtWidgets as qt
from PyQt5.QtWidgets import QSizePolicy
from PyQt5.QtCore import pyqtSignal
from threads.video_loader_thread import VideoLoaderThread
from core.youtube_downloader import YouTubeDownloader
class UrlInputWidget(qt.QWidget):

    video_loader_signal = pyqtSignal(object)
    
    url_input: qt.QLineEdit

    def __init__(self):
        super().__init__()
        layout_url = qt.QVBoxLayout()

        url_layout = qt.QHBoxLayout()

        self.url_input = qt.QLineEdit()
        self.url_input.setPlaceholderText("Entry URL Youtube")

        add_url_btn = qt.QPushButton("Add url")
        add_url_btn.clicked.connect(self.add_url)

        label_url = qt.QLabel("URL:")

        url_layout.addWidget(label_url)
        url_layout.addWidget(self.url_input)
        url_layout.addWidget(add_url_btn)

        layout_url.addLayout(url_layout)

        self.setLayout(layout_url)
        self.setSizePolicy(qt.QSizePolicy.Expanding, qt.QSizePolicy.Fixed) #type: ignore

    def add_url(self):
        url = self.url_input.text().strip()
        
        self.load_video(url)
        if url:
            self.url_input.clear()

    def load_video(self, url: str):
        print("loading video")
        self.loeader_thread = VideoLoaderThread(url)
        self.loeader_thread.video_loader.connect(self.video_loaded)
        self.loeader_thread.start()

    def video_loaded(self, video: YouTubeDownloader):
        print("video cargado")
        self.video_loader_signal.emit(video)
