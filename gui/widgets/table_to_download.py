import PyQt5.QtWidgets as qt
from PyQt5.QtCore import QAbstractTableModel, Qt
import PyQt5.QtCore as qc
from gui.widgets.yt_checkbox_table import YTCheckboxTable
from gui.models.table_record import TableRecord
class TableToDownload(qt.QWidget):

    #TODO: rename newData to data

    data: list[TableRecord]
    newData: dict[str, TableRecord]
    tableLayout: qt.QHBoxLayout
    table: qt.QTableWidget
    headers: tuple
    pathDownload: str

    HEADER_SELECT_INDEX:  int
    HEADER_TITLE_INDEX:  int
    HEADER_URL_CODE_INDEX:  int
    HEADER_MP3_INDEX:  int
    HEADER_RESOLUTION_INDEX:  int
    HEADER_FILE_NAME_INDEX:  int
    HEADER_CAPTIONS_INDEX:  int
    HEADER_SKIP_EXISTED_INDEX:  int

    HEADER_SELECT_LABEL: str
    HEADER_TITLE_LABEL: str
    HEADER_URL_CODE_LABEL: str
    HEADER_MP3_LABEL: str
    HEADER_RESOLUTION_LABEL: str
    HEADER_FILE_NAME_LABEL: str
    HEADER_CAPTIONS_LABEL: str
    HEADER_SKIP_EXISTED_LABEL: str
        
    def __init__(self, path_download: str):
        super().__init__()
        # self.data = []
        self.newData = {}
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
        self.pathDownload = path_download

    def set_columns(self,header: tuple):
        self.table.setColumnCount(len(header))
        self.table.setHorizontalHeaderLabels(header)

    def add_row(self, record: TableRecord):
        row = self.table.rowCount()
        self.table.insertRow(row)

        #checkbox Selection
        self.renderCheckBox(True, row, self.HEADER_SELECT_INDEX, record)

        #Title
        self.renderTitle(record, row)

        #URL code
        self.renderUrlCode(record, row)

        #checkbox onlyMp3
        self.renderCheckBox(False, row, self.HEADER_MP3_INDEX, record)

        #Resolutions
        self.renderResolutions(record, row)

        #fileName
        self.renderFileName(record, row)

        #captions
        self.renderCaptions(record,row)

        #skip existed
        self.renderCheckBox(True, row, self.HEADER_SKIP_EXISTED_INDEX, record)

        # self.data.append(record)
        self.newData[record.urlCode] = record

    def renderCheckBox(self,defaultValue: bool , row: int, column: int, record: TableRecord):
        checkBoxContainer = YTCheckboxTable(defaultValue)

        checkBoxContainer.checkbox.stateChanged.connect(lambda state, column=column: self.on_checkbox_changed(state, column, record))

        self.table.setCellWidget(row, column, checkBoxContainer)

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
        
        comboBox.currentIndexChanged.connect(lambda index, row=row: self.on_resolution_combobox_changed(index,row, record))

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
        
        comboBox.currentIndexChanged.connect(lambda index, row=row: self.on_captions_combobox_changed(index,row, record))

        self.table.setCellWidget(row, self.HEADER_CAPTIONS_INDEX, comboBox)

    def on_resolution_combobox_changed(self, index: str, row: int, record: TableRecord):
        comboBox = self.table.cellWidget(row,self.HEADER_RESOLUTION_INDEX)
        if comboBox is not None:
            value = comboBox.itemData(index)
            print(f"Combo cambió de valor. Index='{index}'. Value='{value}'")
            # tableRecord = self.data[row]
            tableRecord = self.newData[record.urlCode]
            tableRecord.idTag = value

    def on_captions_combobox_changed(self, index: str, row: int, record: TableRecord):
        comboBox = self.table.cellWidget(row,self.HEADER_CAPTIONS_INDEX)
        if comboBox is not None:
            value = comboBox.itemData(index)
            print(f"Combo cambió de valor. Index='{index}'. Value='{value}'")
            # tableRecord = self.data[row]
            tableRecord = self.newData[record.urlCode]
            tableRecord.langCode = value

    def on_checkbox_changed(self,state :int, columnIndex:int, record: TableRecord):
        print("urlCode:", record.urlCode)
        tableRecord = self.newData[record.urlCode]
        if columnIndex == self.HEADER_SELECT_INDEX:
            print("change value for "+ self.HEADER_SELECT_LABEL)
            tableRecord.selection = state
        elif columnIndex == self.HEADER_MP3_INDEX:
            print("change value for "+ self.HEADER_MP3_LABEL)
            tableRecord.onlyMp3 = state
        elif columnIndex == self.HEADER_SKIP_EXISTED_INDEX:
            print("change value for "+ self.HEADER_SKIP_EXISTED_LABEL)
            tableRecord.skipExisted = state

    def get_all_data(self) -> dict[str,TableRecord]:
        return self.newData

    def get_selected_rows(self) -> dict[str,TableRecord]:
        data = self.get_all_data()
        data_filtered = {}
        for video in data.values():
            print("video to filter", video)
            if video.selection == 2:
                data_filtered[video.urlCode] = video

        return data_filtered
    
    def get_row(self,index):
        print(self.data[index])

    def exist_row_by_url(self, url) -> bool:
        for video in self.newData.values():
            if video.url == url:
                return True
            
        return False
    
    def delete_selecteds(self):
        data = self.get_all_data()
        rowsToRemove = []

        for index, urlCode in enumerate(list(data.keys())):
            element = self.newData[urlCode]
            if element.selection == 2:
                rowsToRemove.append(index)
                del self.newData[urlCode]

        for row in reversed(rowsToRemove):
            self.table.removeRow(row)

    def download(self):
        data = self.get_all_data()
        if len(data) == 0:
            print("No hay videos para descargar")
            return
        
        for video in data.values():
            print("descargando", video.url)
            print("video to download", video)
            video.download(video.path_download)
            print("descarga terminada")

