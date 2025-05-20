import PyQt5.QtWidgets as qt
from PyQt5.QtWidgets import QSizePolicy
class UrlInputWidget(qt.QWidget):
    
    url_input: qt.QLineEdit
    

    def __init__(self, callback):
        super().__init__()
        layout_url = qt.QVBoxLayout()

        url_layout = qt.QHBoxLayout()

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