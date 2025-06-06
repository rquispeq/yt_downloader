
from core.youtube_downloader import YouTubeDownloader
from pytubefix import StreamQuery, CaptionQuery
import os
class TableRecord():
    #TODO: create sets and get and a way to manage thos checkbox to be True or false instead or 0 and 2 by PyQt5
    selection : bool
    title: str
    urlCode: str
    url: str
    onlyMp3: bool
    skipExisted: bool
    iVideoTag: int
    iAudioTag: int
    filename: str
    downloader: YouTubeDownloader
    streams: StreamQuery
    path_download: str
    captions: CaptionQuery
    langCode: str
    state: int
    row: int

    def __init__(self,*,selection: bool = True, title: str, urlCode: str,
                 url: str, onlyMp3: bool, skipExisted: bool, iVideoTag: int,
                 filename: str, object: YouTubeDownloader, row: int) -> None:

        self.STATE_READY = 0
        self.STATE_DOWNLOADING = 1
        self.STATE_DOWNLOADED = 2
        self.STATE_ERROR = 3
        self.STATE_SKIPPED = 4
        self.STATE_CANCELLED = 5
        self.STATE_DOWNLOADING_CAPTIONS = 6

        self.STATE_READY_LABEL = "Listo para descargar"
        self.STATE_DOWNLOADING_LABEL ="Descargando"
        self.STATE_DOWNLOADED_LABEL = "Descarga Completada"
        self.STATE_ERROR_LABEL = "Error en la descarga"
        self.STATE_SKIPPED_LABEL = "Omitido, el archivo ya existe"
        self.STATE_CANCELLED_LABEL = "Cancelado"
        self.STATE_DOWNLOADING_CAPTIONS_LABEL = "Descargando captions"

        self.tuple_states = (
            self.STATE_READY_LABEL,
            self.STATE_DOWNLOADING_LABEL,
            self.STATE_DOWNLOADED_LABEL,
            self.STATE_ERROR_LABEL,
            self.STATE_SKIPPED_LABEL,
            self.STATE_CANCELLED_LABEL,
            self.STATE_DOWNLOADING_CAPTIONS_LABEL
        )

        self.video_codec_avc1 = "avc1"
        self.video_codec_av01 = "av01"
        self.video_codec_mp4 = "mp4a"
        self.video_codecs = (self.video_codec_avc1, self.video_codec_av01, self.video_codec_mp4)

        self.audio_codec_mp4 = "mp4a"
        self.audio_codecs = (self.audio_codec_mp4)
        
        self.selection = selection
        self.title = title
        self.urlCode = urlCode
        self.url = url
        self.onlyMp3 = onlyMp3
        self.skipExisted = skipExisted
        self.iVideoTag = iVideoTag
        self.iAudioTag = 0
        self.filename = filename
        self.downloader = object
        self.streams = object.get_streams()
        # self.path_download = "C:/Users/Oghma/Videos"
        self.captions = self.downloader.video.captions
        self.langCode = ""
        # self.row = row
        self.state = self.STATE_READY
        

    def download(self, path: str):

        if not self.onlyMp3:
            print("descargando video")
            self.downloader.download_video(path, self.iVideoTag, self.filename,self.skipExisted)

        if self.onlyMp3:
            print("descargando audio")
            self.downloader.download_audio(self.path_download,0, self.filename, self.skipExisted)

        if self.langCode != 0 and self.langCode != "":
            print("descargando subtitulos")
            self.downloader.downloadCaptions(self.path_download,"en")

            return True
    
    def setSelection(self, val: bool):
        self.selection = val

    def setOnlyMp3(self, val: bool):
        self.onlyMp3 = val

    def setSkipExisted(self, val: bool):
        self.skipExisted = val

    def getState(self):
        return self.tuple_states[self.state]

    def setState(self, newState: int):
        self.state = newState

    def existsFile(self, path: str):
        fullPath = path +"/" + self.filename + ".mp4"
        exists =  os.path.isfile(fullPath)
        return exists
    
    def getCodecs(self):
        codecs: dict[str, dict[str,int]] = {
            "video_codecs": {
                self.video_codec_av01: 0,
                self.video_codec_avc1: 0,
                self.video_codec_mp4: 0

            },
            "audio_codecs": {
                self.audio_codec_mp4: 0
            }
        }
        streams = self.streams
        print("Codecs",vars(streams))
        for stream in streams:
            if stream.type == "video":
                print(dir(stream))
                if self.video_codec_av01 in stream.video_codec:
                    codecs["video_codecs"][self.video_codec_av01] += 1
                elif self.video_codec_avc1 in stream.video_codec:
                    codecs["video_codecs"][self.video_codec_avc1] += 1
                elif self.video_codec_mp4 in stream.video_codec:
                    codecs["video_codecs"][self.video_codec_mp4] += 1
            else:
                if self.audio_codec_mp4 in stream.audio_codec:
                    codecs["audio_codecs"][self.audio_codec_mp4] = +1
                    
        return codecs
