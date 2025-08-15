from typing import List

from opaca import action, AbstractAgent


class LogisticsRobotAgent(AbstractAgent):

    locations = ["zone-A", "zone-B", "zone-C", "zone-D", "zone-E"]
    cur_loc: str
    inventory = ["ball", "shovel", "towel"]
    items = {
        "zone-A": ["shelf", "bin", "container", "pallet", "skid", "tote"],
        "zone-B": ["box", "wrap", "tape", "rope", "strap"],
        "zone-C": ["desk", "chair", "computer", "printer", "fax-machine"],
        "zone-D": ["broom", "mop", "vacuum-cleaner", "dustpan", "cloth"],
        "zone-E": ["toilet", "sink", "shower", "curtain", "towel"]
    }

    def __init__(self, loc, **kwargs):
        super(LogisticsRobotAgent, self).__init__(**kwargs)
        assert loc in self.locations
        self.cur_loc = loc

    @action
    def get_zone(self) -> str:
        """
        Gets the current zone of the warehouse robot.
        """
        return self.cur_loc

    @action
    def move_to_zone(self, zone: str) -> bool:
        """
        Moves the warehouse robot to the given zone.
        """
        if (new_zone := self._match_zone(zone)) is not None:
            self.cur_loc = new_zone
            return True
        return False

    @action
    def get_inventory(self) -> List[str]:
        """
        Get the inventory of the warehouse robot.
        """
        return self.inventory

    @action
    def pickup_item(self, item: str) -> bool:
        """
        Picks up an item from the zone the warehouse robot is currently in.
        """
        if item not in self.items[self.cur_loc]:
            return False
        self.inventory.append(item)
        return True

    @action
    def drop_item(self, item: str) -> bool:
        """
        Drops an item into the zone the warehouse robot is currently in.
        """
        if item not in self.inventory:
            return False
        self.inventory.remove(item)
        return True

    def _match_zone(self, in_zone: str) -> str | None:
        match_zone = in_zone.replace("-", " ").replace("zone", "").strip().lower()

        for zone in self.locations:
            if match_zone == zone.replace("-", " ").replace("zone", "").strip().lower():
                return zone
        return None
