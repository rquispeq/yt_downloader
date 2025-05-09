
from core.youtube_downloader import YouTubeDownloader

class TableRecord():
    def __init__(self,*,selection: int = 2, title: str, urlCode: str, onlyMp3: int, SkipExisted: int, idTag: int, filename: str, object: YouTubeDownloader) -> None:
        self.selection = selection
        self.title = title
        self.urlCode = urlCode
        self.onlyMp3 = onlyMp3
        self.skipExisted = SkipExisted
        self.idTag = idTag
        self.filename = filename
        self.object = object
        self.resolutions = object.get_streams()