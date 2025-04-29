import PyQt5.QtWidgets as qt
from PyQt5.QtWidgets import QSizePolicy
class UrlInputWidget(qt.QWidget):
    def __init__(self, callback):
        super().__init__()
        layout_url = qt.QVBoxLayout()
        # layout_url.setContentsMargins(0,10,0,10)
        # layout_url.setSpacing(0)

        url_layout = qt.QHBoxLayout()
        # url_layout.setContentsMargins(0,0,0,0)
        # url_layout.setSpacing(5)

        self.url_input = qt.QLineEdit()
        self.url_input.setPlaceholderText("Entry URL Youtube")

        add_url_btn = qt.QPushButton("Add url")
        add_url_btn.clicked.connect(callback)

        label_url = qt.QLabel("URL:")

        url_layout.addWidget(label_url)
        url_layout.addWidget(self.url_input)
        url_layout.addWidget(add_url_btn)

        layout_url.addLayout(url_layout)

        self.setLayout(layout_url)
        self.setSizePolicy(qt.QSizePolicy.Expanding, qt.QSizePolicy.Fixed) #type: ignore