import random

from opaca import AbstractAgent, action


class SensorAgent(AbstractAgent):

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
        super(SensorAgent, self).__init__(**kwargs)

    @action
    def get_temperature(self, room_id: int) -> float:
        """
        Returns the measured temperature in Celsius. If no room was found with the given room id
        returns -1.
        """
        return -1 if room_id not in self.rooms.keys() else round(random.uniform(15, 28), 1)

    @action
    def get_co2_level(self, room_id: int) -> int:
        """
        Returns the measured CO2 level in parts per million.
        If no room was found with the given room id returns -1.
        """
        return -1 if room_id not in self.rooms.keys() else random.choice([400, 500, 600, 800, 1000, 1200])

    @action
    def get_humidity(self, room_id: int) -> int:
        """
        Returns the measured humidity in percentage. If no room was found with the given room id
        returns -1.
        """
        return -1 if room_id not in self.rooms.keys() else random.randint(20, 80)

    @action
    def get_noise(self, room_id: int) -> int:
        """
        Returns the measured noise in decibel. If no room was found with the given room id
        returns -1.
        """
        return -1 if room_id not in self.rooms.keys() else random.randint(30, 80)

    @action
    def check_sensor_battery(self, room_id: int) -> int:
        """
        Returns the current battery level for this room sensor in percentage.
        If no room was found with the given room id returns -1.
        """
        return -1 if room_id not in self.rooms.keys() else random.randint(10, 100)

    @action
    def get_complete_info(self, room_id: int) -> str:
        """
        Returns all the available sensor information within the room.
        """
        if room_id not in self.rooms.keys():
            return "No room with that Id."
        return (f'Complete Information for room {self.rooms[room_id]}:\n'
                f'Temperature: {self.get_temperature(room_id)}°C\n'
                f'CO2 Level: {self.get_co2_level(room_id)}ppm\n'
                f'Humidity: {self.get_humidity(room_id)}%\n'
                f'Noise: {self.get_noise(room_id)} decibel\n'
                f'Sensor Battery Level: {self.check_sensor_battery(room_id)}')
