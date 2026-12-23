"""The installed package, without the help of the source tree."""
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import MediaType
from tutubo.ytmus import MusicArtist, MusicTrack


class TestInstalledSkill(unittest.TestCase):
    def test_imports_outside_the_source_tree(self):
        with tempfile.TemporaryDirectory() as empty:
            result = subprocess.run([sys.executable, "-E", "-c", "import ovos_skill_youtube_music"],
                                    cwd=empty, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr[-600:])

    def test_an_artist_result_is_a_playlist_of_its_songs(self):
        from ovos_skill_youtube_music import YoutubeMusicSkill
        songs = [{"videoId": "a1", "title": "La Grange", "artist": "ZZ Top"},
                 {"videoId": "b2", "title": "Tush", "artist": "ZZ Top"}]
        found = [MusicArtist({"artist": "ZZ Top", "browseId": "UC1", "songs": {"results": songs}}),
                 MusicTrack({"videoId": "c3", "title": "Legs", "artist": "ZZ Top"})]
        skill = YoutubeMusicSkill(bus=FakeBus(), skill_id="ytmusic.test")
        self.addCleanup(skill.default_shutdown)
        with patch("ovos_skill_youtube_music.search_yt_music", return_value=found):
            artist, song = skill.search_youtube_music("zz top", MediaType.MUSIC)
        self.assertEqual(artist.title, "ZZ Top (Featured Tracks)")
        self.assertEqual([e.title for e in artist], ["La Grange", "Tush"])
        self.assertEqual(song.title, "Legs")


if __name__ == "__main__":
    unittest.main()
