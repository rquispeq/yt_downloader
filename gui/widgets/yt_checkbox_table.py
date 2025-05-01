from PyQt5.QtCore import Qt
import PyQt5.QtWidgets as qt

class YTCheckboxTable(qt.QWidget):
    def __init__(self, checked: bool):
        super().__init__()
        self.checkbox = qt.QCheckBox()
        self.checkbox.setChecked(checked)
        
        # checkbox_widget = qt.QWidget()
        checkbox_layout = qt.QHBoxLayout(self)
        checkbox_layout.addWidget(self.checkbox)
        checkbox_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        checkbox_layout.setContentsMargins(0,0,0,0)

        # self.checkbox = self.checkbox

