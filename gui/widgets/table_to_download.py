import PyQt5.QtWidgets as qt
from PyQt5.QtCore import Qt
from gui.widgets.yt_checkbox_table import YTCheckboxTable
class TableToDownload(qt.QWidget):
    def __init__(self):
        super().__init__()

        self.tableLayout = qt.QHBoxLayout()
        self.table = qt.QTableWidget()

        self.table.setRowCount(0)

        self.HEADER_SELECT_INDEX = 0
        self.HEADER_TITLE_INDEX = 1
        self.HEADER_URL_CODE_INDEX = 2
        self.HEADER_MP3_INDEX = 3
        self.HEADER_SKIP_EXISTED_INDEX = 4
        self.HEADER_RESOLUTION_INDEX = 5
        self.HEADER_FILE_NAME_INDEX = 6

        self.HEADER_SELECT_LABEL = "Selection"
        self.HEADER_TITLE_LABEL = "Title"
        self.HEADER_URL_CODE_LABEL = "URL Code"
        self.HEADER_MP3_LABEL = "Only mp3"
        self.HEADER_SKIP_EXISTED_LABEL = "Skip Existed"
        self.HEADER_RESOLUTION_LABEL = "Resolution"
        self.HEADER_FILE_NAME_LABEL = "File Name"

        header = (
            self.HEADER_SELECT_LABEL,
            self.HEADER_TITLE_LABEL,
            self.HEADER_URL_CODE_LABEL,
            self.HEADER_MP3_LABEL,
            self.HEADER_SKIP_EXISTED_LABEL,
            self.HEADER_RESOLUTION_LABEL,
            self.HEADER_FILE_NAME_LABEL
        )
        self.set_columns(header)

        self.tableLayout.addWidget(self.table)
        self.setLayout(self.tableLayout)

    def set_columns(self,header):
        self.table.setColumnCount(len(header))
        self.table.setHorizontalHeaderLabels(header)

    def add_row(self, data):
        row = self.table.rowCount()
        self.table.insertRow(row)

        #Title
        title = qt.QTableWidgetItem(data["title"])
        flags = title.flags() & ~Qt.ItemFlag.ItemIsEditable
        title.setFlags(flags) #type: ignore
        self.table.setItem(row, self.HEADER_TITLE_INDEX, title)

        #URL code
        url_code_text = qt.QTableWidgetItem(data["url code"])
        flags = url_code_text.flags() & ~Qt.ItemFlag.ItemIsEditable
        url_code_text.setFlags(flags) #type: ignore
        self.table.setItem(row, self.HEADER_URL_CODE_INDEX, url_code_text)

        #fileName
        self.table.setItem(row, self.HEADER_FILE_NAME_INDEX, qt.QTableWidgetItem(data["Filename"]))

        #creating checkboxes
        cells_checkbox = (self.HEADER_SELECT_INDEX,self.HEADER_MP3_INDEX,self.HEADER_SKIP_EXISTED_INDEX)
        for pos in cells_checkbox:
            # checkbox = qt.QCheckBox()
            checkbox = YTCheckboxTable(False)
            if pos in (self.HEADER_SELECT_INDEX,self.HEADER_SKIP_EXISTED_INDEX):
                checkbox = YTCheckboxTable(checked=True) #type: ignore
                # checkbox.setChecked(True)
            # checkbox_widget = qt.QWidget()
            # checkbox_layout = qt.QHBoxLayout(checkbox_widget)
            # checkbox_layout.addWidget(checkbox)
            # checkbox_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            # checkbox_layout.setContentsMargins(0,0,0,0)

            # checkbox_widget.checkbox = checkbox

            self.table.setCellWidget(row, pos, checkbox)

        #creating combobox

        elements_combo_box = []
        for quality in data["streams"]:
            print(quality.itag,vars(quality))
            # TODO: hay videos que no tiene tipo av01 sino otro codec, debe crearse los elementos del combobox de manera que todos tengan el mismo codec disponible
            if quality.type == "video" and quality.subtype == "mp4" and "av01." in quality.video_codec:
                print("\n")
                element_video = {
                    "type" : quality.type,
                    "text_video" : f"{quality.resolution}/{quality.fps}fps {quality.subtype}"
                    # "text_video": "asd"
                }
                elements_combo_box.append(element_video)
        
        options = [item["text_video"] for item in elements_combo_box]
        combo_box = qt.QComboBox()
        combo_box.addItems(options)

        self.table.setCellWidget(row, self.HEADER_RESOLUTION_INDEX, combo_box)

    def create_checkbox(self):
        cells_checkbox = (self.HEADER_SELECT_INDEX,self.
        HEADER_MP3_INDEX,self.HEADER_SKIP_EXISTED_INDEX)

    def get_all_data(self):
        rows_data = []

        row_count = self.table.rowCount()
        colum_count = self.table.columnCount()

        columns_name = [
            self.table.horizontalHeaderItem(col).text() #type: ignore
            for col in range(colum_count)
        ]

        for row in range(row_count):
            row_data = {}
            for col in range(colum_count):
                column_name = columns_name[col]
                print(column_name)
                cell = self.table.item(row,col)
                if cell: #if is Text
                    print("text cell:",cell.text())
                    value = cell.text()
                else: #if cell is a widget
                    cell = self.table.cellWidget(row,col)
                    if isinstance(cell,qt.QComboBox):
                        print("combobox")
                        print(cell.currentText())
                        value = cell.currentText()
                    elif hasattr(cell, "checkbox"):
                        print("checkbox")
                        value = cell.checkbox.isChecked() #type: ignore
                    else:
                        print("Cell in table doesn't have a valid instance")
                        value = None
                row_data[column_name] = value
                        
                print(type(cell))
            
            rows_data.append(row_data)
        
        print("ALL DATA",len(rows_data),rows_data)
        return rows_data