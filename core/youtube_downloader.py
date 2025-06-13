from pytubefix import YouTube, StreamQuery, Stream, CaptionQuery
import os
import subprocess
class YouTubeDownloader:
    url: str
    video: YouTube
    title: str
    video_id: str
    streams: StreamQuery
    captions: CaptionQuery
    idTagSelected: int
    path_download: str

    def __init__(self, video: YouTube):
        self.url = video.watch_url
        self.video = video
        self.set_basic_info()
        self.idTagSelected = 0

    def get_title(self):
        return self.title

    def get_streams(self) -> StreamQuery:
        return self.streams
    
    def get_captions(self):
        return self.captions

    def download_audio(self, path, idTag: int, filename: str, skipExisted = False):
        if idTag == 0 :
            audio_stream = self.video.streams.filter(only_audio=True).first()
        else:
            audio_stream = self.video.streams.get_by_itag(idTag)
        print("audio stream encontrado")
        if audio_stream:
            filename = filename + "." + audio_stream.subtype
            print("descargando audiostream")
            return audio_stream.download(output_path=path,filename=filename,skip_existing=skipExisted)
        else:
            raise Exception("No audio stream available")

    def download_video(self, path: str, idtag: int, filename: str, skipExisted = False):
        # print("RESOLUTION TO DOWNLOAD",dir(self.get_streams()))
        # video_stream = self.get_streams().filter(res=resolution, progressive=True).first()
        video_stream = self.get_streams()
        video_to_download: Stream
        video: Stream
        for video in video_stream:
            print(video)
            print(video.itag)
            if idtag == video.itag: 
                print("itag encontrado")
                video_to_download: Stream = video
                break

        
        if video_to_download:
            # videoFilename: str = path + "/video." + video_to_download.subtype
            videoFilePath = video_to_download.download(output_path=path,filename=filename+ "." + video_to_download.subtype,skip_existing=skipExisted)

            if not video_to_download.is_progressive: 
                streamAudio = self.get_streams().get_audio_only()

                if streamAudio and videoFilePath:
                    audioFilePath: str|None = self.download_audio(path, streamAudio.itag, filename + "audio", skipExisted)
                    if audioFilePath:
                        self.joinVideoAndAudio(videoFilePath,audioFilePath, path, filename)
        else:
            print("error")
            # raise Exception(f"No hay video en resolución {video["resolution"]}")

        return True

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

    def joinVideoAndAudio(self,videoPath: str, audioPath: str, path: str, filename: str):
        print("creando un archivo de audio y video")

        outTempPath = path + "/" + filename + "_temp.mp4"
        outPath = path + "/" + filename + ".mp4"
        
        subprocess.run([
            "ffmpeg", "-i", videoPath, "-i", audioPath,
            "-c:v", "copy", "-c:a", "aac","-movflags", "+faststart", outTempPath,
            
        ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW, check=True)

        if os.path.exists(videoPath):
            os.remove(videoPath)

        if os.path.exists(audioPath):
            os.remove(audioPath)

        if os.path.exists(outTempPath):
            os.rename(outTempPath, outPath)

        print("Video final descargado (unido video y audio)")


