import unittest
from unittest.mock import MagicMock, patch, call
import os
import datetime
from core.youtube_downloader import YouTubeDownloader


def make_downloader(title="Test Title", author="Test Author", publish_date=None):
    video = MagicMock()
    video.title = title
    video.author = author
    video.watch_url = "https://youtube.com/watch?v=test"
    video.video_id = "test"
    video.streams = MagicMock()
    video.captions = MagicMock()
    video.publish_date = publish_date
    return YouTubeDownloader(video)


class TestEmbedAudioMetadata(unittest.TestCase):

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    def test_embeds_title_and_author(self, mock_replace, mock_run):
        downloader = make_downloader(title="My Song", author="My Artist")
        downloader._embed_audio_metadata("/some/path/file.m4a")

        args = mock_run.call_args[0][0]
        self.assertIn("title=My Song", args)
        self.assertIn("artist=My Artist", args)
        self.assertIn("album=My Artist", args)

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    def test_embeds_year_when_publish_date_available(self, mock_replace, mock_run):
        pub_date = datetime.datetime(2023, 5, 10)
        downloader = make_downloader(publish_date=pub_date)
        downloader._embed_audio_metadata("/some/path/file.m4a")

        args = mock_run.call_args[0][0]
        self.assertIn("date=2023", args)

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    def test_no_date_flag_when_publish_date_is_none(self, mock_replace, mock_run):
        downloader = make_downloader(publish_date=None)
        downloader._embed_audio_metadata("/some/path/file.m4a")

        args = mock_run.call_args[0][0]
        date_flags = [a for a in args if isinstance(a, str) and a.startswith("date=")]
        self.assertEqual(date_flags, [])

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    def test_uses_splitext_for_temp_filename(self, mock_replace, mock_run):
        downloader = make_downloader()
        downloader._embed_audio_metadata("/some/path/mysong.m4a")

        temp_path = mock_run.call_args[0][0][-1]
        self.assertEqual(temp_path, "/some/path/mysong_meta.m4a")
        mock_replace.assert_called_once_with("/some/path/mysong_meta.m4a", "/some/path/mysong.m4a")

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    def test_ffmpeg_y_flag_present(self, mock_replace, mock_run):
        downloader = make_downloader()
        downloader._embed_audio_metadata("/some/path/file.m4a")

        args = mock_run.call_args[0][0]
        self.assertIn("-y", args)

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    def test_sanitizes_control_chars_in_metadata(self, mock_replace, mock_run):
        downloader = make_downloader(title="Song\nWith\rNewlines", author="Artist\nName")
        downloader._embed_audio_metadata("/some/path/file.m4a")

        args = mock_run.call_args[0][0]
        self.assertIn("title=Song WithNewlines", args)
        self.assertIn("artist=Artist Name", args)


class TestJoinVideoAndAudio(unittest.TestCase):

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    @patch("core.youtube_downloader.os.remove")
    @patch("core.youtube_downloader.os.path.exists", return_value=False)
    def test_embeds_metadata_in_merged_file(self, mock_exists, mock_remove, mock_replace, mock_run):
        downloader = make_downloader(title="My Video", author="Channel Name")
        downloader.joinVideoAndAudio("/tmp/video.mp4", "/tmp/audio.m4a", "/tmp", "output")

        args = mock_run.call_args[0][0]
        self.assertIn("title=My Video", args)
        self.assertIn("artist=Channel Name", args)
        self.assertIn("album=Channel Name", args)

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    @patch("core.youtube_downloader.os.remove")
    @patch("core.youtube_downloader.os.path.exists", return_value=False)
    def test_uses_os_replace_for_final_rename(self, mock_exists, mock_remove, mock_replace, mock_run):
        downloader = make_downloader()
        downloader.joinVideoAndAudio("/tmp/video.mp4", "/tmp/audio.m4a", "/tmp", "output")

        expected_temp = os.path.join("/tmp", "output_temp.mp4")
        expected_out = os.path.join("/tmp", "output.mp4")
        mock_replace.assert_called_once_with(expected_temp, expected_out)

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    @patch("core.youtube_downloader.os.remove")
    @patch("core.youtube_downloader.os.path.exists", return_value=False)
    def test_includes_year_when_publish_date_set(self, mock_exists, mock_remove, mock_replace, mock_run):
        pub_date = datetime.datetime(2021, 3, 15)
        downloader = make_downloader(publish_date=pub_date)
        downloader.joinVideoAndAudio("/tmp/video.mp4", "/tmp/audio.m4a", "/tmp", "output")

        args = mock_run.call_args[0][0]
        self.assertIn("date=2021", args)

    @patch("core.youtube_downloader.subprocess.run")
    @patch("core.youtube_downloader.os.replace")
    @patch("core.youtube_downloader.os.remove")
    @patch("core.youtube_downloader.os.path.exists", return_value=False)
    def test_ffmpeg_y_flag_present(self, mock_exists, mock_remove, mock_replace, mock_run):
        downloader = make_downloader()
        downloader.joinVideoAndAudio("/tmp/video.mp4", "/tmp/audio.m4a", "/tmp", "output")

        args = mock_run.call_args[0][0]
        self.assertIn("-y", args)


class TestDownloadAudioMetadata(unittest.TestCase):

    def _make_stream(self, subtype='mp4'):
        stream = MagicMock()
        stream.subtype = subtype
        stream.download.return_value = f"/tmp/file.{subtype}"
        return stream

    @patch("core.youtube_downloader.os.path.exists", return_value=False)
    def test_prefers_mp4_stream_when_embed_metadata_true(self, mock_exists):
        downloader = make_downloader()
        mp4_stream = self._make_stream('mp4')
        downloader.video.streams.filter.return_value.first.return_value = mp4_stream

        with patch.object(downloader, '_embed_audio_metadata') as mock_embed:
            downloader.download_audio("/tmp", 0, "file", embed_metadata=True)

        filter_calls = downloader.video.streams.filter.call_args_list
        self.assertTrue(any(
            c == call(only_audio=True, subtype='mp4') for c in filter_calls
        ))

    @patch("core.youtube_downloader.os.path.exists", return_value=False)
    def test_calls_embed_metadata_when_flag_true(self, mock_exists):
        downloader = make_downloader()
        mp4_stream = self._make_stream('mp4')
        downloader.video.streams.filter.return_value.first.return_value = mp4_stream

        with patch.object(downloader, '_embed_audio_metadata') as mock_embed:
            downloader.download_audio("/tmp", 0, "file", embed_metadata=True)
            mock_embed.assert_called_once()

    @patch("core.youtube_downloader.os.path.exists", return_value=False)
    def test_skips_embed_metadata_when_flag_false(self, mock_exists):
        downloader = make_downloader()
        stream = self._make_stream('webm')
        downloader.video.streams.filter.return_value.first.return_value = stream

        with patch.object(downloader, '_embed_audio_metadata') as mock_embed:
            downloader.download_audio("/tmp", 0, "file", embed_metadata=False)
            mock_embed.assert_not_called()

    @patch("core.youtube_downloader.os.path.exists", return_value=True)
    def test_skips_embed_when_file_existed_and_skip_existed_true(self, mock_exists):
        downloader = make_downloader()
        stream = self._make_stream('mp4')
        downloader.video.streams.filter.return_value.first.return_value = stream

        with patch.object(downloader, '_embed_audio_metadata') as mock_embed:
            downloader.download_audio("/tmp", 0, "file", skipExisted=True, embed_metadata=True)
            mock_embed.assert_not_called()

    @patch("core.youtube_downloader.os.path.exists", return_value=False)
    def test_does_not_prefer_mp4_when_embed_metadata_false(self, mock_exists):
        downloader = make_downloader()
        stream = self._make_stream('webm')
        downloader.video.streams.filter.return_value.first.return_value = stream

        downloader.download_audio("/tmp", 0, "file", embed_metadata=False)

        filter_calls = downloader.video.streams.filter.call_args_list
        self.assertFalse(any(
            c == call(only_audio=True, subtype='mp4') for c in filter_calls
        ))


if __name__ == "__main__":
    unittest.main()
