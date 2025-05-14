import PyQt5.QtWidgets as qt
from PyQt5.QtCore import QAbstractTableModel, Qt
import PyQt5.QtCore as qc
from gui.widgets.yt_checkbox_table import YTCheckboxTable
from gui.models.table_record import TableRecord
class TableToDownload(qt.QWidget):

    data: list[TableRecord]
    
    def __init__(self):
        super().__init__()
        self.idTagSelected = 0
        self.data = []
        self.tableLayout = qt.QHBoxLayout()
        self.table = qt.QTableWidget()

        self.table.setRowCount(0)

        self.HEADER_SELECT_INDEX = 0
        self.HEADER_TITLE_INDEX = 1
        self.HEADER_URL_CODE_INDEX = 2
        self.HEADER_MP3_INDEX = 3
        self.HEADER_RESOLUTION_INDEX = 4
        self.HEADER_FILE_NAME_INDEX = 5
        self.HEADER_CAPTIONS_INDEX = 6
        self.HEADER_SKIP_EXISTED_INDEX = 7

        self.HEADER_SELECT_LABEL = "Selection"
        self.HEADER_TITLE_LABEL = "Title"
        self.HEADER_URL_CODE_LABEL = "URL Code"
        self.HEADER_MP3_LABEL = "Only mp3"
        self.HEADER_RESOLUTION_LABEL = "Resolution"
        self.HEADER_FILE_NAME_LABEL = "File Name"
        self.HEADER_CAPTIONS_LABEL = "Captions"
        self.HEADER_SKIP_EXISTED_LABEL = "Skip Existed"

        self.headers = (
            self.HEADER_SELECT_LABEL,
            self.HEADER_TITLE_LABEL,
            self.HEADER_URL_CODE_LABEL,
            self.HEADER_MP3_LABEL,
            self.HEADER_RESOLUTION_LABEL,
            self.HEADER_FILE_NAME_LABEL,
            self.HEADER_CAPTIONS_LABEL,
            self.HEADER_SKIP_EXISTED_LABEL
        )
        self.set_columns(self.headers)

        self.tableLayout.addWidget(self.table)
        self.setLayout(self.tableLayout)

    def set_columns(self,header):
        self.table.setColumnCount(len(header))
        self.table.setHorizontalHeaderLabels(header)

    def add_row(self, record: TableRecord):
        row = self.table.rowCount()
        self.table.insertRow(row)

        #Title
        self.renderTitle(record, row)

        #URL code
        self.renderUrlCode(record, row)

        #fileNameS
        self.renderFileName(record, row)

        #creating checkboxes
        cells_checkbox = (self.HEADER_SELECT_INDEX,self.HEADER_MP3_INDEX,self.HEADER_SKIP_EXISTED_INDEX)
        for pos in cells_checkbox:
            # checkbox = qt.QCheckBox()
            checkboxContainer = YTCheckboxTable(False)
            if pos in (self.HEADER_SELECT_INDEX,self.HEADER_SKIP_EXISTED_INDEX):
                checkboxContainer = YTCheckboxTable(checked=True) #type: ignore
            checkboxContainer.checkbox.stateChanged.connect(lambda state, row=row, pos=pos: self.on_checkbox_changed(state,row, pos))
            self.table.setCellWidget(row, pos, checkboxContainer)

        self.renderResolutions(record, row)
        #creating combobox for Resolution cell
        # combo_box = qt.QComboBox()
        # print("Filling Combobox")
        # for quality in record.resolutions:
        #     # print(quality.itag,dir(quality))
        #     # TODO: hay videos que no tiene tipo av01 sino otro codec, debe crearse los elementos del combobox de manera que todos tengan el mismo codec disponible
        #     if quality.type == "video" and quality.is_progressive:
        #         print("item", dir(quality))
        #         element_video = {
        #             "type" : quality.type,
        #             "text_video" : f"{quality.resolution}/{quality.fps}fps {quality.subtype}",
        #             "idtag": quality.itag
        #             # "text_video": "asd"
        #         }
        #         # elements_combo_box.append(element_video)
        #         combo_box.addItem(element_video["text_video"], element_video["idtag"])
                
        # print("\n")
        # # options = [item["text_video"] for item in elements_combo_box]
        # record.idTag = combo_box.itemData(0)
        # self.data.append(record)
        
        # combo_box.currentIndexChanged.connect(lambda index, row=row: self.on_combobox_changed(index,row))

        # self.table.setCellWidget(row, self.HEADER_RESOLUTION_INDEX, combo_box)

        self.renderCaptions(record,row)
        self.data.append(record)

    def renderTitle(self, record: TableRecord, row: int):
        title = qt.QTableWidgetItem(record.title)
        title.setToolTip(record.title)
        flags = title.flags() & ~Qt.ItemFlag.ItemIsEditable
        title.setFlags(flags) #type: ignore
        self.table.setItem(row, self.HEADER_TITLE_INDEX, title)

    def renderUrlCode(self, record: TableRecord, row: int):
        url_code_text = qt.QTableWidgetItem(record.urlCode)
        url_code_text.setToolTip(record.urlCode)
        flags = url_code_text.flags() & ~Qt.ItemFlag.ItemIsEditable
        url_code_text.setFlags(flags) #type: ignore
        self.table.setItem(row, self.HEADER_URL_CODE_INDEX, url_code_text)

    def renderFileName(self, record: TableRecord, row: int):
        fileName = qt.QTableWidgetItem(record.filename)
        fileName.setToolTip(record.filename)
        self.table.setItem(row, self.HEADER_FILE_NAME_INDEX,fileName )

    def renderResolutions(self, record: TableRecord, row: int):
        comboBox = qt.QComboBox()
        for quality in record.resolutions:
            # print(quality.itag,dir(quality))
            # TODO: hay videos que no tiene tipo av01 sino otro codec, debe crearse los elementos del combobox de manera que todos tengan el mismo codec disponible
            if quality.type == "video" and quality.is_progressive:
                print("item", dir(quality))
                element_video = {
                    "type" : quality.type,
                    "text_video" : f"{quality.resolution}/{quality.fps}fps {quality.subtype}",
                    "idtag": quality.itag
                    # "text_video": "asd"
                }
                # elements_combo_box.append(element_video)
                comboBox.addItem(element_video["text_video"], element_video["idtag"])
        # options = [item["text_video"] for item in elements_combo_box]
        record.idTag = comboBox.itemData(0)
        
        
        comboBox.currentIndexChanged.connect(lambda index, row=row: self.on_resolution_combobox_changed(index,row))

        self.table.setCellWidget(row, self.HEADER_RESOLUTION_INDEX, comboBox)

    def renderCaptions(self, record: TableRecord, row: int):
        comboBox = qt.QComboBox()
        print("Filling Combobox Captions")

        comboBox.addItem("Sin subtítulos", 0)
        for caption in record.captions:
            element = {
                "code": caption.code,
                "text": caption.name
            }
            comboBox.addItem(element["text"], element["code"])
                
        # set the first option as default option
        record.langCode = comboBox.itemData(0)
        
        comboBox.currentIndexChanged.connect(lambda index, row=row: self.on_captions_combobox_changed(index,row))

        self.table.setCellWidget(row, self.HEADER_CAPTIONS_INDEX, comboBox)

    def on_resolution_combobox_changed(self, index: str, row: int):
        comboBox = self.table.cellWidget(row,self.HEADER_RESOLUTION_INDEX)
        if comboBox is not None:
            value = comboBox.itemData(index)
            print(f"Combo cambió de valor. Index='{index}'. Value='{value}'")
            tableRecord = self.data[row]
            tableRecord.idTag = value

    def on_captions_combobox_changed(self, index: str, row: int):
        comboBox = self.table.cellWidget(row,self.HEADER_CAPTIONS_INDEX)
        if comboBox is not None:
            value = comboBox.itemData(index)
            print(f"Combo cambió de valor. Index='{index}'. Value='{value}'")
            tableRecord = self.data[row]
            tableRecord.langCode = value

    def on_checkbox_changed(self,state :int, row: int, columnIndex:int):
        tableRecord = self.data[row]
        if columnIndex == self.HEADER_SELECT_INDEX:
            tableRecord.selection = state
        elif columnIndex == self.HEADER_MP3_INDEX:
            tableRecord.onlyMp3 = state
        elif columnIndex == self.HEADER_SKIP_EXISTED_INDEX:
            tableRecord.skipExisted = state

    def get_all_data(self) -> list[TableRecord]:
        rows_data = []

        return self.data

        # row_count = self.table.rowCount()
        # colum_count = self.table.columnCount()

        # columns_name = [
        #     self.table.horizontalHeaderItem(col).text() #type: ignore
        #     for col in range(colum_count)
        # ]

        # for row in range(row_count):
        #     row_data = {}
        #     row_data["position"] = row
        #     for col in range(colum_count):
        #         column_name = columns_name[col]
        #         print(column_name)
        #         cell = self.table.item(row,col)
        #         if cell: #if is Text
        #             print("text cell:",cell.text())
        #             value = cell.text()
        #         else: #if cell is a widget
        #             cell = self.table.cellWidget(row,col)
        #             if isinstance(cell,qt.QComboBox):
        #                 print("combobox")
        #                 print(cell.currentData())
        #                 value = cell.currentData()
        #             elif hasattr(cell, "checkbox"):
        #                 print("checkbox")
        #                 value = cell.checkbox.isChecked() #type: ignore
        #             else:
        #                 print("Cell in table doesn't have a valid instance")
        #                 value = None
        #         row_data[column_name] = value
                        
        #         # print(type(cell))
            
        #     rows_data.append(row_data)
        
        # # print("ALL DATA",len(rows_data),rows_data)
        # return rows_data
    
    def get_selected_rows(self) -> list[TableRecord]:
        data = self.get_all_data()
        data_filtered = []
        for video in data:
            print("video to filter", video)
            if video.selection == 2:
                data_filtered.append(video)

        return data_filtered
    
    def get_row(self,index):
        print(self.data[index])

    def get_row_by_url(self, url):
        for video in self.data:
            if video.url == url:
                return True
            
        return False
    