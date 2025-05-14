
from core.youtube_downloader import YouTubeDownloader
from pytubefix import StreamQuery, CaptionQuery

class TableRecord():
    #TODO: create sets and get and a way to manage thos checkbox to be True or false instead or 0 and 2 by PyQt5
    selection : int
    title: str
    urlCode: str
    url: str
    onlyMp3: int
    skipExisted: int
    idTag: int
    filename: str
    downloader: YouTubeDownloader
    resolutions: StreamQuery
    path_download: str
    captions: CaptionQuery
    langCode: str

    def __init__(self,*,selection: int = 2, title: str, urlCode: str, url: str, onlyMp3: int, skipExisted: int, idTag: int, filename: str, object: YouTubeDownloader) -> None:
        self.selection = selection
        self.title = title
        self.urlCode = urlCode
        self.url = url
        self.onlyMp3 = onlyMp3
        self.skipExisted = skipExisted
        self.idTag = idTag
        self.filename = filename
        self.downloader = object
        self.resolutions = object.get_streams()
        self.path_download = "C:/Users/Oghma/Videos"
        self.captions = self.downloader.video.captions
        self.langCode = ""

    def download(self, path: str):
        skip = False

        if self.skipExisted == 2:
            skip = True

        if self.onlyMp3 != 2:
            print("descargando video")
            self.downloader.download_video(path, self.idTag, self.filename, skip)

        if self.onlyMp3 == 2:
            print("descargando audio")
            self.downloader.download_audio(self.path_download,0, self.filename, skipExisted=skip)

        if self.langCode != 0 and self.langCode != "":
            print("descargando subtitulos")
            self.downloader.downloadCaptions(self.path_download,"en")

    # def validate_download(self):