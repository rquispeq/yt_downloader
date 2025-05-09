from pytubefix import YouTube

class YouTubeDownloader:
    def __init__(self, url):
        self.url = url
        self.video = YouTube(url)
        self.set_basic_info()
        self.idTagSelected = 0

    def get_title(self):
        return self.title

    def get_streams(self):
        return self.streams

    def download_audio(self, path):
        audio_stream = self.video.streams.filter(only_audio=True).first()
        if audio_stream:
            audio_stream.download(output_path=path)
        else:
            raise Exception("No audio stream available")

    def download_video(self, path, idtag):
        print("RESOLUTION TO DOWNLOAD",dir(self.get_streams()))
        # video_stream = self.get_streams().filter(res=resolution, progressive=True).first()
        video_stream = self.get_streams()
        video_to_download = 0
        for video in video_stream:
            print(dir(video))
            print(video.itag)
            if idtag == video.itag: 
                print("itag encontrado")
                video_to_download = video
                break
        if video_to_download:
            video_to_download.download(output_path=path)
        else:
            print("error")
            # raise Exception(f"No hay video en resolución {video["resolution"]}")
    
    def set_basic_info(self):
        self.title = self.video.title
        self.video_id = self.video.video_id
        self.streams = self.video.streams

