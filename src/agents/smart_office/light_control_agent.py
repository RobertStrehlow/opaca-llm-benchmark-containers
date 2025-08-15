from opaca import action, AbstractAgent


class LightControlAgent(AbstractAgent):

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
        100: "VIP Room"
    }

    def __init__(self, **kwargs):
        super(LightControlAgent, self).__init__(**kwargs)

    @action
    def turn_on_lights(self, room_id: int) -> bool:
        """
        Turns the light on in the room by its room id. Returns false if the room does not exist.
        """
        if room_id not in self.rooms.keys():
            return False
        return True

    @action
    def turn_off_lights(self, room_id: int) -> bool:
        """
        Turns the light off in the room by its room id. Returns false if the room does not exist.
        """
        if room_id not in self.rooms.keys():
            return False
        return True

    @action
    def set_light_intensity(self, room_id: int, intensity: float) -> bool:
        """
        Sets the light intensity of a room by its room id. Specify the intensity with a number
        between 0.0 and 1.0. Returns false if the room does not exist or the intensity is invalid.
        """
        if room_id not in self.rooms.keys() or not .0 <= intensity <= 1.0:
            return False
        return True

    @action
    def activate_emergency_lights(self) -> None:
        """
        Activate the emergency lights in all room. Does not return anything.
        """
        pass
