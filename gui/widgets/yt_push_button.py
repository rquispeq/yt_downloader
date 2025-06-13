
import PyQt5.QtWidgets as qt

class YTPushButton(qt.QPushButton):

    def __init__(self, text:str = ""):
        super().__init__(text)

        self.originalText: str = self.text()

    def enableLoad(self, alternative_text: str):
        self.setText(alternative_text)
        self.setEnabled(False)

    def disableLoad(self):
        self.setText(self.originalText)
        self.setEnabled(True)
        