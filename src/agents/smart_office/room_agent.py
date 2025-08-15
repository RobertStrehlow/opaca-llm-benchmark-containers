from typing import List, Dict

from opaca import AbstractAgent, action


class RoomAgent(AbstractAgent):

    rooms = {
        1: "Experience Hub",
        2: "Conference Room",
        3: "Management Office",
        4: "Focus Space",
        5: "Design Thinking Space",
        6: "Co-Working Space",
        7: "Robot Development Space",
        8: "Robot Testing Area",
        9: "Bathroom Women",
        10: "Bathroom Men",
        11: "Bathroom Uni",
        12: "Kitchen",
        13: "Server Room",
        100: "VIP Room",
    }

    def __init__(self, **kwargs):
        super(RoomAgent, self).__init__(**kwargs)

    @action
    def get_rooms(self) -> Dict[int, str]:
        """
        Returns a JSON object containing the room ids and the room names.
        """
        return self.rooms

    @action
    def get_room_ids(self) -> List[int]:
        """
        Returns a list of all room ids.
        """
        return list(self.rooms.keys())

    @action
    def get_room_names(self) -> List[str]:
        """
        Returns a list of all the room names.
        """
        return list(self.rooms.values())

    @action
    def get_room_name(self, room_id: int) -> str:
        """
        Returns the name of a room belonging to the given room id.
        """
        return self.rooms[room_id]

    @action
    def get_room_id(self, room_name: str) -> int:
        """
        Returns the id of a room belonging to the given room name.
        """
        for id_, room in self.rooms.items():
            if room_name.lower() in room.lower():
                return id_
        return -1

    @action
    def check_availability(self, room_id: int) -> bool:
        """
        Checks the availability of a room by its room id. Returns true if the room is available,
        false otherwise. Also returns false if the room id is invalid.
        """
        if room_id not in self.rooms.keys():
            return False
        return room_id % 2 == 0

    @action
    def book_room(self, room_id: int) -> bool:
        """
        Book a room by its room id. Returns true if the room was successfully booked. Returns
        false if the room is already booked or the room id is invalid.
        """
        if room_id not in self.rooms.keys():
            return False
        if not self.check_availability(room_id):
            return False
        return True
