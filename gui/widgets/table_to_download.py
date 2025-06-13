import re
import unicodedata
import PyQt5.QtWidgets as qt
from PyQt5.QtCore import QAbstractTableModel, Qt, pyqtSignal
import PyQt5.QtCore as qc
from gui.widgets.yt_checkbox_table import YTCheckboxTable
from gui.models.table_record import TableRecord
from core.youtube_downloader import YouTubeDownloader
from pytubefix import Stream
from utils.constants import DEFAULT_RESOLUTION
class TableToDownload(qt.QWidget):

    #TODO: rename newData to data
    data: list[TableRecord]
    newData: dict[str, TableRecord]
    newDataList: list
    tableLayout: qt.QHBoxLayout
    # table: qt.QTableWidget
    headers: tuple
    pathDownload: str
    onlyMp3State: bool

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
        self.newData = {}
        self.newDataList = []
        self.tableLayout = qt.QHBoxLayout()
        self.table = qt.QTableWidget()
        self.onlyMp3State = False
        self.defaultResolutionVideo = ""

        self.table.setRowCount(0)

        self.HEADER_SELECT_INDEX = 0
        self.HEADER_TITLE_INDEX = 1
        self.HEADER_URL_CODE_INDEX = 2
        self.HEADER_MP3_INDEX = 3
        self.HEADER_RESOLUTION_INDEX = 4
        self.HEADER_FILE_NAME_INDEX = 5
        self.HEADER_CAPTIONS_INDEX = 6
        self.HEADER_SKIP_EXISTED_INDEX = 7
        self.HEADER_STATE_INDEX = 8

        self.HEADER_SELECT_LABEL = "Selection"
        self.HEADER_TITLE_LABEL = "Title"
        self.HEADER_URL_CODE_LABEL = "URL Code"
        self.HEADER_MP3_LABEL = "Only Audio"
        self.HEADER_RESOLUTION_LABEL = "Resolution"
        self.HEADER_FILE_NAME_LABEL = "File Name"
        self.HEADER_CAPTIONS_LABEL = "Captions"
        self.HEADER_SKIP_EXISTED_LABEL = "Skip Existed"
        self.HEADER_STATE_LABEL = "Estado"

        self.headers = (
            self.HEADER_SELECT_LABEL,
            self.HEADER_TITLE_LABEL,
            self.HEADER_URL_CODE_LABEL,
            self.HEADER_MP3_LABEL,
            self.HEADER_RESOLUTION_LABEL,
            self.HEADER_FILE_NAME_LABEL,
            self.HEADER_CAPTIONS_LABEL,
            self.HEADER_SKIP_EXISTED_LABEL,
            self.HEADER_STATE_LABEL
        )
        self.set_columns(self.headers)

        self.tableLayout.addWidget(self.table)
        self.setLayout(self.tableLayout)
        self.pathDownload = path_download

    def setPathDownload(self, newPath: str):
        self.pathDownload = newPath

    def set_columns(self,header: tuple):
        self.table.setColumnCount(len(header))
        self.table.setHorizontalHeaderLabels(header)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(self.HEADER_TITLE_INDEX, qt.QHeaderView.Stretch) #type: ignore

        # self.table.setColumnWidth(self.HEADER_TITLE_INDEX, 200)
        self.table.setColumnWidth(self.HEADER_FILE_NAME_INDEX, 200)
        self.table.setColumnWidth(self.HEADER_RESOLUTION_INDEX, 250)
        self.table.setColumnWidth(self.HEADER_CAPTIONS_INDEX, 120)
        self.table.setColumnWidth(self.HEADER_STATE_INDEX, 150)

    def createRecord(self, video: YouTubeDownloader):
        filename =  self.safe_filename(video.get_title())
        self.add_row(video, filename)
        
    def safe_filename(self,title: str) -> str:

        # Normalizar
        name = unicodedata.normalize("NFKD", title)

        # Eliminar caracteres prohibidos
        name = re.sub(r'[<>:"/\\|?*]', '_', name)

        # Limpiar espacios y puntos al final
        name = name.strip().rstrip('.')

        # Evitar nombres reservados
        reserved = {"CON", "PRN", "AUX", "NUL"} | {f"COM{i}" for i in range(1,10)} | {f"LPT{i}" for i in range(1,10)}
        if name.upper() in reserved:
            name = f"_{name}"

        # Limitar longitud
        max_length = 100
        if len(name) > max_length:
            name = name[:max_length]

        return f"{name}"

    def add_row(self, video, filename):
        row = 0 #insert new elemento at top
        self.table.insertRow(row)

        record = TableRecord(
            selection=True,
            title=video.get_title(),
            urlCode=video.video_id,
            url = video.url,
            onlyMp3= self.onlyMp3State,
            skipExisted= True,
            iVideoTag=0,
            filename= filename,
            object=video,
            row=row
        )

        #checkbox Selection
        self.renderCheckBox(True, row, self.HEADER_SELECT_INDEX, record)

        #Title
        self.renderTitle(record, row)

        #URL code
        self.renderUrlCode(record, row)

        #checkbox onlyMp3
        self.renderCheckBox(self.onlyMp3State, row, self.HEADER_MP3_INDEX, record)

        #Resolutions
        self.renderResolutions(record, row)

        #fileName
        self.renderFileName(record, row)

        #captions
        self.renderCaptions(record,row)

        #skip existed
        self.renderCheckBox(True, row, self.HEADER_SKIP_EXISTED_INDEX, record)

        #state 
        self.renderState(record, row)

        # self.data.append(record)
        self.newData[record.urlCode] = record

        self.renderIndexRecords()

    def setDefaultResolutionVideo(self, defaultValue: str):
        self.defaultResolutionVideo = defaultValue
        self.setNewDefaultResolution()

    def renderState(self, record: TableRecord, row: int):
        labelState = record.getState()
        labelwidget = qt.QTableWidgetItem(labelState)
        labelwidget.setToolTip(labelState)
        flags = labelwidget.flags() & ~Qt.ItemFlag.ItemIsEditable
        labelwidget.setFlags(flags) #type: ignore
        self.table.setItem(row, self.HEADER_STATE_INDEX, labelwidget)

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
        codecs = record.getCodecs()
        video_codecs: dict[str,int] = codecs["video_codecs"]
        videoCodec = max(video_codecs, key=video_codecs.get) #type: ignore

        audio_codecs: dict[str,int] = codecs["audio_codecs"]
        audioCodec = max(audio_codecs, key=audio_codecs.get) #type: ignore

        defaultIndex = 0
        index = 0
        defaultIndexFound = False
        for quality in record.streams:
            # print(quality.itag,dir(quality))
            # TODO: hay videos que no tiene tipo av01 sino otro codec, debe crearse los elementos del combobox de manera que todos tengan el mismo codec disponible
            if quality.type == "video" and not record.onlyMp3 and quality.video_codec.startswith(videoCodec):
                print("ITEM", vars(quality))

                element_video = {
                    "type" : quality.type,
                    "text_video" : f"{quality.resolution}/{quality.fps}fps {quality.subtype} | {quality.filesize_mb}Mb",
                    # "text_video": f"idtag: {quality.itag} / {quality.resolution}/{quality.fps}fps {quality.subtype} - {quality.video_codec}",
                    "idtag": quality.itag
                }
                comboBox.addItem(element_video["text_video"], element_video["idtag"])
                print("\n")

                if quality.resolution == self.defaultResolutionVideo:
                    defaultIndex = index
                    defaultIndexFound = True

                index += 1
            elif quality.type == "audio" and record.onlyMp3 and quality.audio_codec.startswith(audioCodec):
                print("audio", vars(quality))
                if quality.type == "audio":
                    element_video = {
                        "type" : quality.type,
                        "text_video" : f"{round(quality.bitrate/1000)}kbps {quality.subtype}",
                        # "text_video" : f"idtag: {quality.itag} / {quality.bitrate/1000}kbps {quality.subtype} - {quality.audio_codec}",
                        "idtag": quality.itag
                    }
                    comboBox.addItem(element_video["text_video"], element_video["idtag"])
                    print("\n")

        # options = [item["text_video"] for item in elements_combo_box]
        if record.onlyMp3:
            record.iAudioTag = quality.itag #the last itag created in for
            comboBox.setCurrentIndex(comboBox.count() - 1)
        else:
            record.iVideoTag = comboBox.itemData(0)
        
        if not self.onlyMp3State:
            if not defaultIndexFound or self.defaultResolutionVideo == "default":
                defaultIndex = 0 

            comboBox.setCurrentIndex(defaultIndex)
            record.iVideoTag = comboBox.itemData(defaultIndex)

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

    def on_resolution_combobox_changed(self, index: int, row: int, record: TableRecord):
        comboBox: qt.QComboBox = self.table.cellWidget(row,self.HEADER_RESOLUTION_INDEX)
        if comboBox is not None:
            value = comboBox.itemData(index)
            print(f"Combo cambió de valor. Index='{index}'. Value='{value}'")
            # tableRecord = self.data[row]
            tableRecord = self.newData[record.urlCode]

            if record.onlyMp3:
                tableRecord.iAudioTag = value
            else:
                tableRecord.iVideoTag = value

    def on_captions_combobox_changed(self, index: int, row: int, record: TableRecord):
        comboBox: qt.QComboBox = self.table.cellWidget(row,self.HEADER_CAPTIONS_INDEX)
        if comboBox is not None:
            value = comboBox.itemData(index)
            print(f"Combo cambió de valor. Index='{index}'. Value='{value}'")
            # tableRecord = self.data[row]
            tableRecord = self.newData[record.urlCode]
            tableRecord.langCode = value

    def on_checkbox_changed(self,state :int, columnIndex:int, record: TableRecord):
        print("urlCode:", record.urlCode)
        tableRecord = self.newData[record.urlCode]
        val = state == 2
        if columnIndex == self.HEADER_SELECT_INDEX:
            print("change value for "+ self.HEADER_SELECT_LABEL)
            tableRecord.setSelection(val)
        elif columnIndex == self.HEADER_MP3_INDEX:
            print("change value for "+ self.HEADER_MP3_LABEL)
            # val = state == 2
            tableRecord.setOnlyMp3(val)
            self.renderResolutions(record, self.newDataList.index(record.urlCode))
        elif columnIndex == self.HEADER_SKIP_EXISTED_INDEX:
            print("change value for "+ self.HEADER_SKIP_EXISTED_LABEL)
            # val = state == 2
            tableRecord.setSkipExisted(val)

    def get_all_data(self) -> dict[str,TableRecord]:
        data = {}

        for index, keyData in enumerate(self.newDataList):
            data[keyData] = self.newData[keyData]
        return data


    def get_selected_rows(self) -> dict[str,TableRecord]:
        data = self.get_all_data()
        data_filtered = {}
        for video in data.values():
            print("video to filter", video)
            if video.selection:
                data_filtered[video.urlCode] = video

        return data_filtered
    
    def get_row(self,index):
        print(self.data[index])

    def exist_row_by_url(self, url) -> bool:
        for video in self.newData.values():
            if video.url == url:
                return True
            
        return False
    
    #method that is called by a Signal in class ToDownloadFrame
    def on_delete_selecteds(self):
        data = self.get_selected_rows()
        rowsToRemove = []

        for urlCode in list(data.keys()):
            element = self.newData[urlCode]
            index = self.newDataList.index(urlCode)
            if element.selection:
                rowsToRemove.append(index)
                del self.newData[urlCode]

        for row in reversed(rowsToRemove):
            self.table.removeRow(row)

        self.renderIndexRecords()

    def download(self, video_loader_signal):
        data = self.get_selected_rows()
        if len(data) == 0:
            print("No hay videos para descargar")
            return
        
        for video in data.values():
            print("video to download", video)
            row = self.newDataList.index(video.urlCode)
            video_loader_signal.emit(row, video.STATE_DOWNLOADING_LABEL)
            video.setState(video.STATE_DOWNLOADING)

            exists = video.existsFile(self.pathDownload)

            if not exists or not video.skipExisted:
                print("descargando", video.url)
                video.download(self.pathDownload)
                video_loader_signal.emit(row, video.STATE_DOWNLOADED_LABEL)
                video.setState(video.STATE_DOWNLOADED)
            else:
                print("file exists, skipped")
                video_loader_signal.emit(row, video.STATE_SKIPPED_LABEL)
                video.setState(video.STATE_SKIPPED)

            print("descarga terminada")

    def changeStateRecord(self, row: int, newState: str):
        cell = self.table.item(row, self.HEADER_STATE_INDEX)
        if cell:
            cell.setText(newState)
            cell.setToolTip(newState)
        
    def on_delete_url_processed(self):
        data = self.get_all_data()
        rowsToRemove = []

        for index, urlCode in enumerate(list(data.keys())):
            element = self.newData[urlCode]
            if element.state == element.STATE_DOWNLOADED:
                rowsToRemove.append(self.newDataList.index(element.urlCode))
                del self.newData[urlCode]

        for row in reversed(rowsToRemove):
            self.table.removeRow(row)

        self.renderIndexRecords()


    def get_processed_rows(self) -> dict[str,TableRecord]:
        data = self.get_all_data()
        data_filtered = {}
        for video in data.values():
            print("video to filter", video)
            if video.state == video.STATE_DOWNLOADED:
                data_filtered[video.urlCode] = video

        return data_filtered
    
    def renderIndexRecords(self):
        if len(self.newData) >=1:
            lastValue = list(self.newData.keys())[-1]
            self.newDataList.insert(0, lastValue)
        else:
            self.newDataList = []

    def musicMode(self, state: bool):
        self.onlyMp3State = state
        print("changing checkbox for every record")
        data = self.get_all_data()
        # index = self.newDataList
        for row, (key, value)  in enumerate(data.items()):
            ytCheckBox: YTCheckboxTable = self.table.cellWidget(row, self.HEADER_MP3_INDEX)
            if isinstance(ytCheckBox, YTCheckboxTable):
                ytCheckBox.checkbox.setChecked(state)
                value.setOnlyMp3(state)

    def setNewDefaultResolution(self):
        data = self.get_all_data()

        for rowIndex, urlCode in enumerate(data):
            cell: qt.QComboBox = self.table.cellWidget(rowIndex, self.HEADER_RESOLUTION_INDEX)
            if cell and isinstance(cell, qt.QComboBox):
                print("cambiando la resolucion")

                for i in range(cell.count()):
                    optionText = cell.itemText(i)

                    if self.defaultResolutionVideo == DEFAULT_RESOLUTION:
                        cell.setCurrentIndex(0)
                        break

                    if self.defaultResolutionVideo in optionText:
                        cell.setCurrentIndex(i)
                        break

                itag = cell.itemData(cell.currentIndex())
                record = self.newData[urlCode]
                record.iVideoTag = itag

