from typing import List

from opaca import AbstractAgent, action


class MusicPlayerAgent(AbstractAgent):

    track_playing = -1
    playing = False
    volume = 5
    tracks = [
        "Echoes in the Rain",
        "Starlight Serenade",
        "Midnight Mirage",
        "Crimson Horizon",
        "Whispers of the Wind",
        "Neon Dreams",
        "Solace in the Shadows",
        "Golden Skies",
        "Rhythm of the Heartbeat",
        "Aurora's Embrace",
    ]

    def __init__(self, **kwargs):
        super(MusicPlayerAgent, self).__init__(**kwargs)

    @action
    def play_track(self, track_id: int = -1) -> bool:
        """
        Starts to play a song. Specify the song with its track id. If no track id was specified,
        resumes to play the last song. Returns true if the song starts playing, false otherwise.
        """
        if self.track_playing == -1 and track_id == -1:
            self.track_playing = 0
            self.playing = True
            return True
        elif self.track_playing != -1 and track_id == -1:
            self.playing = True
            return True
        elif 0 <= track_id < len(self.tracks):
            self.track_playing = track_id
            self.playing = True
            return True
        return False

    @action
    def pause_track(self) -> bool:
        """
        Stops the currently playing song. Returns true if the song was paused, false otherwise.
        """
        self.playing = False
        return True

    @action
    def skip_to_next_track(self) -> int:
        """
        Skips to the next track in the list. Returns the track_id of the next track.
        """
        self.track_playing = (self.track_playing + 1) % len(self.tracks)
        return self.track_playing

    @action
    def skip_to_previous_track(self) -> int:
        """
        Skips to the previous track in the list. Returns the track_id of the previous track.
        """
        self.track_playing = (self.track_playing + len(self.tracks) - 1) % len(self.tracks)
        return self.track_playing

    @action
    def get_current_volume(self) -> int:
        """
        Returns the current volume of the music player. The volume has a range of 0 to 10.
        """
        return self.volume

    @action
    def increase_volume(self) -> int:
        """
        Increases the volume by 1 point to a maximum of 10. Returns the updated volume.
        """
        self.volume += 1
        if self.volume > 10:
            self.volume = 10
        return self.volume

    @action
    def decrease_volume(self) -> int:
        """
        Decrease the volume by 1 point to a minimum of 0. Returns the updated volume.
        """
        self.volume -= 1
        if self.volume < 0:
            self.volume = 0
        return self.volume

    @action
    def adjust_volume(self, volume: int) -> int:
        """
        Set the volume to the given value. The volume has a range of 0 to 10. Returns the updated
        volume. Returns -1 if the given value was out of range.
        """
        if not 0 <= volume <= 10:
            return -1
        self.volume = volume
        return self.volume

    @action
    def mute(self) -> int:
        """
        Mutes the song and sets the volume to 0. Returns the updated volume.
        """
        return self.adjust_volume(0)

    @action
    def get_current_track(self) -> str:
        """
        Gets the currently playing track. Returns "No track currently playing" if no track is playing.
        """
        if not self.playing:
            return "No track currently playing"
        return self.tracks[self.track_playing]

    @action
    def get_track_ids(self) -> List[int]:
        """
        Returns a list of all valid track ids.
        """
        return list(range(0, len(self.tracks)))

    @action
    def get_tracks(self) -> List[str]:
        """
        Returns a list of all the track names.
        """
        return self.tracks

    @action
    def get_id_by_track(self, track: str) -> int:
        """
        Returns the id to the given track name. If no id with the given track was found, returns -1.
        """
        for n in range(0, len(self.tracks)):
            if track.lower() == self.tracks[n].lower():
                return n
        return -1

    @action
    def get_track_by_id(self, track_id: int) -> str:
        """
        Returns the track name to the given id.
        """
        if not 0 <= track_id < len(self.tracks):
            return "No track found with that id."
        return self.tracks[track_id]
