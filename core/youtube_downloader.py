from pytubefix import YouTube, StreamQuery, Stream, CaptionQuery
import os
class YouTubeDownloader:
    url: str
    video: YouTube
    title: str
    video_id: str
    streams: StreamQuery
    captions: CaptionQuery
    idTagSelected: int
    path_download: str

    def __init__(self, url):
        self.url = url
        self.video = YouTube(url)
        self.set_basic_info()
        self.idTagSelected = 0
        self.path_download = "C:/Users/Oghma/Videos"

        print("captions del video")
        print(vars(self.video.captions))
        

    def get_title(self):
        return self.title

    def get_streams(self) -> StreamQuery:
        return self.streams
    
    def get_captions(self):
        return self.captions

    def download_audio(self, path, idTag: int, filename: str, skipExisted = False):
        audio_stream = self.video.streams.filter(only_audio=True).first()
        print("audio stream encontrado")
        if audio_stream:
            filename = filename + "." + audio_stream.subtype
            print("descargando audiostream")
            audio_stream.download(output_path=path,filename=filename,skip_existing=skipExisted)
        else:
            raise Exception("No audio stream available")

    def download_video(self, path: str, idtag: int, filename: str, skipExisted = False):
        # print("RESOLUTION TO DOWNLOAD",dir(self.get_streams()))
        # video_stream = self.get_streams().filter(res=resolution, progressive=True).first()
        video_stream = self.get_streams()
        video_to_download = 0
        video: Stream
        for video in video_stream:
            print(video)
            print(video.itag)
            if idtag == video.itag: 
                print("itag encontrado")
                video_to_download = video
                break
        if video_to_download:
            video_to_download.download(output_path=path,filename=filename + "." + video_to_download.subtype,skip_existing=skipExisted)
        else:
            print("error")
            # raise Exception(f"No hay video en resolución {video["resolution"]}")

    def downloadCaptions(self, path: str, lang_code: str) -> bool:
        #TODO: Only download by default in english (line 71). Have to change to the parameter lang_code
        print("captions")
        print(self.captions)
        captions = self.captions
        if not captions:
            print("Video no tiene subtitulos")
            return False
        
        caption = captions["a.en"]
        if not caption:
            print("No hay subtitulos con el idioma seleccionado: " + str(caption))
            return False
        
        filename = f"{self.title}_{lang_code}.srt"
        # caption.save_captions(path + "/ " +filename)
        srtData = caption.generate_srt_captions()
        file_path = os.path.join(path, filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(srtData)
        print("subtitulo descargado")

        return True
    
    def set_basic_info(self):
        self.title = self.video.title
        self.video_id = self.video.video_id
        self.streams = self.video.streams
        self.captions = self.video.captions

