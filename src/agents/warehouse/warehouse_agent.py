from typing import List

from opaca import action, AbstractAgent


class WarehouseAgent(AbstractAgent):

    locations = ["zone-A", "zone-B", "zone-C", "zone-D", "zone-E"]
    items = {
        "zone-A": ["shelf", "bin", "container", "pallet", "skid", "tote"],
        "zone-B": ["box", "wrap", "tape", "rope", "strap"],
        "zone-C": ["desk", "chair", "computer", "printer", "fax-machine"],
        "zone-D": ["broom", "mop", "vacuum-cleaner", "dustpan", "cloth"],
        "zone-E": ["toilet", "sink", "shower", "curtain", "towel"]
    }

    def __init__(self, **kwargs):
        super(WarehouseAgent, self).__init__(**kwargs)

    @action
    def get_item_location(self, item: str) -> str:
        """
        Gets the location of a given item in the warehouse. Returns an empty string if the item
        was not found.
        """
        for key, value in self.items.items():
            if item.lower() in value:
                return key
        return ""

    @action
    def get_inventory(self, zone: str) -> List[str]:
        """
        Gets the inventory of the given zone from the warehouse.
        """
        match_zone = self._match_zone(zone)
        if not match_zone:
            return ["No zone found by that name"]
        return self.items[match_zone]

    @action
    def get_zones(self) -> List[str]:
        """
        Returns the list of available zones in the warehouse.
        """
        return self.locations

    @action
    def add_item_to_zone(self, item: str, zone: str) -> bool:
        """
        Adds a single item to the given zone to the warehouse.
        """
        match_zone = self._match_zone(zone)
        if not match_zone:
            return False
        self.items[match_zone].append(item)
        return True

    @action
    def remove_item_from_zone(self, item: str, zone: str) -> bool:
        """
        Removes a single item from the given zone of the warehouse.
        """
        match_zone = self._match_zone(zone)
        if not match_zone:
            return False
        if item not in self.items[match_zone]:
            return False
        self.items[match_zone].remove(item)
        return True

    def _match_zone(self, in_zone: str) -> str | None:
        match_zone = in_zone.replace("-", " ").replace("zone", "").strip().lower()

        for zone in self.locations:
            if match_zone == zone.replace("-", " ").replace("zone", "").strip().lower():
                return zone
        return None
