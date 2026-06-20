from pytubefix import YouTube, StreamQuery, Stream, CaptionQuery
import os
import subprocess
import sys

def _get_ffmpeg_path() -> str:
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, 'ffmpeg.exe')
    return 'ffmpeg'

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

    def download_audio(self, path, idTag: int, filename: str, skipExisted = False, embed_metadata: bool = True):
        if idTag == 0:
            if embed_metadata:
                audio_stream = self.video.streams.filter(only_audio=True, subtype='mp4').first()
                if not audio_stream:
                    audio_stream = self.video.streams.filter(only_audio=True).first()
            else:
                audio_stream = self.video.streams.filter(only_audio=True).first()
        else:
            audio_stream = self.video.streams.get_by_itag(idTag)
        print("audio stream encontrado")
        if audio_stream:
            filename_with_ext = filename + "." + audio_stream.subtype
            target_path = os.path.join(path, filename_with_ext)
            file_already_existed = os.path.exists(target_path)
            print("descargando audiostream")
            download_path = audio_stream.download(output_path=path, filename=filename_with_ext, skip_existing=skipExisted)
            if embed_metadata and download_path and not (skipExisted and file_already_existed):
                self._embed_audio_metadata(download_path)
            return download_path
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
                    audioFilePath: str|None = self.download_audio(path, streamAudio.itag, filename + "audio", skipExisted, embed_metadata=False)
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

        outTempPath = os.path.join(path, filename + "_temp.mp4")
        outPath = os.path.join(path, filename + ".mp4")

        title = self.video.title.replace('\n', ' ').replace('\r', '').strip()
        author = self.video.author.replace('\n', ' ').replace('\r', '').strip()

        cmd = [
            _get_ffmpeg_path(), "-y", "-i", videoPath, "-i", audioPath,
            "-c:v", "copy", "-c:a", "aac", "-movflags", "+faststart",
            "-metadata", f"title={title}",
            "-metadata", f"artist={author}",
            "-metadata", f"album={author}",
        ]
        if self.video.publish_date:
            cmd += ["-metadata", f"date={self.video.publish_date.year}"]
        cmd.append(outTempPath)

        subprocess.run(cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW, check=True)

        if os.path.exists(videoPath):
            os.remove(videoPath)

        if os.path.exists(audioPath):
            os.remove(audioPath)

        os.replace(outTempPath, outPath)

        print("Video final descargado (unido video y audio)")

    def _embed_audio_metadata(self, file_path: str):
        base, ext = os.path.splitext(file_path)
        temp_path = base + "_meta" + ext

        title = self.video.title.replace('\n', ' ').replace('\r', '').strip()
        author = self.video.author.replace('\n', ' ').replace('\r', '').strip()

        cmd = [
            _get_ffmpeg_path(), "-y", "-i", file_path,
            "-c", "copy",
            "-metadata", f"title={title}",
            "-metadata", f"artist={author}",
            "-metadata", f"album={author}",
        ]
        if self.video.publish_date:
            cmd += ["-metadata", f"date={self.video.publish_date.year}"]
        cmd.append(temp_path)

        subprocess.run(cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW, check=True)

        os.replace(temp_path, file_path)


