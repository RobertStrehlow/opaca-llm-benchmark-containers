from opaca import AbstractAgent, action


class SocialAgent(AbstractAgent):

    def __init__(self, **kwargs):
        super(SocialAgent, self).__init__(**kwargs)

    @action(description="Follow an arist.")
    def follow_artist(self, artist: str) -> bool:
        return True

    @action(description="Unfollow an arist")
    def unfollow_artist(self, artist: str) -> bool:
        return True

    @action(description="Likes a track.")
    def like_track(self, track: str) -> bool:
        return True
