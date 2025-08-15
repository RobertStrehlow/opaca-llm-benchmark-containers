from typing import List, Dict

from opaca import AbstractAgent, action


class PlaylistAgent(AbstractAgent):

    names = {42: "Oblivion Soundtrack", 43: "Minecraft Soundtrack", 44: "Some Temporary Songs", 45: "Save for later", 46: "New Findings"}
    songs = {42: ["Through the Valleys", "Harvest Dawn", "King and Country", "Wings of Kynareth", "Glory of Cyrodiil"],
             43: ["Subwoofer Lullaby", "Haggstrom", "Minecraft", "Mice On Venus", "Wet Hands", "Sweden"],
             44: ["Song 1", "Song 2", "Song 3", "Song 4", "Song 5"],
             45: ["Song 1", "Song 2", "Song 3", "Song 4", "Song 5"],
             46: []}
    id_ct = 100

    def __init__(self, **kwargs):
        super(PlaylistAgent, self).__init__(**kwargs)

    @action
    def create_playlist(self, playlist_name: str, songs: List[str] = None) -> int:
        """
        Create a new playlist. Provide a name for the playlist. Optionally provide a list of songs
        that should already be added to the playlist. Returns the generated id for the playlist.
        """
        self.names[self.id_ct] = playlist_name
        self.songs[self.id_ct] = songs
        self.id_ct += 1
        return self.id_ct - 1

    @action
    def create_multiple_playlists(self, playlist_names: List[str], playlist_songs: List[List[str]]) -> List[int]:
        """
        Create multiple playlists at once. Takes in a list of playlist names and another list with
        the same length with lists containing the songs to each of the playlists.
        Returns a list of generated ids for the playlists in the input order. Returns a list with -1
        if an error occurred.
        """
        ids = []
        try:
            for name, songs in zip(playlist_names, playlist_songs):
                self.names[self.id_ct] = name
                self.songs[self.id_ct] = songs
                ids.append(self.id_ct)
                self.id_ct += 1
            return ids
        except Exception as e:
            print(e)
            return [-1]

    @action
    def delete_playlist(self, playlist_id: int) -> bool:
        """
        Deletes a playlist with its playlist id. Returns true if the playlist was deleted.
        """
        if playlist_id not in self.names.keys():
            return False
        del self.names[playlist_id]
        del self.songs[playlist_id]
        return True

    @action
    def add_song_to_playlist(self, playlist_id: int, song_name: str) -> List[str]:
        """
        Adds a single song to a playlist. Specify the playlist with its playlist id.
        Returns the updated list of songs for the playlist. If no playlist was found by that
        id, returns an empty list.
        """
        if playlist_id not in self.songs.keys():
            return []
        self.songs[playlist_id].append(song_name)
        return self.songs[playlist_id]

    @action
    def remove_song_from_playlist(self, playlist_id: int, song_name: str) -> bool:
        """
        Removes a song from a playlist. Specify the playlist with its playlist id. Provide
        the full name of the song. Returns true if the song was removed from the playlist. If
        the playlist nor the song exist, returns false.
        """
        if playlist_id not in self.songs.keys() or song_name not in self.songs[playlist_id]:
            return False
        self.songs[playlist_id].remove(song_name)
        return True

    @action
    def rename_playlist(self, playlist_id: int, new_name: str) -> bool:
        """
        Renames a playlist. Specify the playlist with its playlist id and provide a new name.
        Returns true if the playlist was renamed successfully. Returns false if the playlist id
        is invalid.
        """
        if playlist_id not in self.names.keys():
            return False
        self.names[playlist_id] = new_name
        return True

    @action
    def get_playlist_names(self) -> List[str]:
        """
        Returns a list of all the playlist names.
        """
        return list(self.names.values())

    @action
    def get_playlists(self) -> Dict[str, List[str]]:
        """
        Returns a JSON object of all playlist names as keys and their songs as values.
        """
        playlists = {}
        for name, songs in zip(self.names.values(), self.songs.values()):
            playlists[name] = songs
        return playlists

    @action
    def get_playlist_songs(self, playlist_id: int) -> List[str]:
        """
        Returns a list of all the songs of the playlist. Specify the playlist with its playlist id.
        """
        if playlist_id not in self.names.keys():
            return []
        return self.songs[playlist_id]

    @action
    def get_playlist_id(self, playlist_name: str) -> int:
        """
        Returns the playlist id of the playlist. Specify the playlist with its full name.
        """
        for id_, name in self.names.items():
            if name.lower() == playlist_name.lower():
                return id_
        return -1
