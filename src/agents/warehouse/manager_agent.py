from typing import Dict

from opaca import action, AbstractAgent


class ManagerAgent(AbstractAgent):

    warehouse_name: str = "Super Awesome Warehouse"
    address: str = "Industrial Street 1"
    owner: str = "John Warehouse"
    email: str = "Warehouse@mail.com"
    zone_sizes: Dict[str, int] = {
        "zone-A": 2000,
        "zone-B": 1000,
        "zone-C": 750,
        "zone-D": 750,
        "zone-E": 500
    }

    def __init__(self, **kwargs):
        super(ManagerAgent, self).__init__(**kwargs)

    @action
    def get_warehouse_name(self) -> str:
        """
        Get the name of the warehouse.
        """
        return self.warehouse_name

    @action
    def get_warehouse_address(self) -> str:
        """
         Get the address of the warehouse.
        """
        return self.address

    @action
    def get_warehouse_owner(self) -> str:
        """
        Get the name of the owner of the warehouse.
        """
        return self.owner

    @action
    def get_warehouse_email(self) -> str:
        """
        Get the contact email address of the warehouse.
        """
        return self.email

    @action
    def get_warehouse_area_size(self) -> int:
        """
        Get the total area size of the warehouse in square meters.
        """
        return sum(self.zone_sizes.values())

    @action
    def get_warehouse_zone_sizes(self) -> Dict[str, int]:
        """
        Get the area sizes of each zone within the warehouse in square meters.
        """
        return self.zone_sizes

    @action
    def get_warehouse_zone_size(self, zone: str) -> int:
        """
        Get the area size for the given zone within the warehouse in square meters.
        If the given zone is not found within the warehouse, a -1 is returned.
        """
        match_zone = self._match_zone(zone)
        if not match_zone:
            return -1
        return self.zone_sizes[match_zone]

    def _match_zone(self, in_zone: str) -> str | None:
        match_zone = in_zone.replace("-", " ").replace("zone", "").strip().lower()

        for zone in self.zone_sizes.keys():
            if match_zone == zone.replace("-", " ").replace("zone", "").strip().lower():
                return zone
        return None
