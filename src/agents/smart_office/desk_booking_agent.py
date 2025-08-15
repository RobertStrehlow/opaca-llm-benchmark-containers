from typing import List

from opaca import AbstractAgent, action


class DeskBookingAgent(AbstractAgent):

    desks: List[int] = [i for i in range(0, 10)]

    def __init__(self, **kwargs):
        super(DeskBookingAgent, self).__init__(**kwargs)

    @action
    def is_free(self, desk: int) -> bool:
        """
        Returns true if the desk with the given desk id is free and available to book.
        """
        return desk in self.desks and desk % 2 == 0

    @action
    def book_desk(self, desk: int) -> bool:
        """
        Books the desk with the given desk id. Returns true if the desk was successfully booked.
        Returns false otherwise. Possible errors could include an invalid desk id or the desk not
        being available to book.
        """
        return True if self.is_free(desk) else False

    @action
    def get_desks(self) -> List[int]:
        """
        Returns a list of all desk ids.
        """
        return self.desks
