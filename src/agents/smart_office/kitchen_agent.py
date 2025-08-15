import random
from typing import List

from opaca import action, AbstractAgent


class KitchenAgent(AbstractAgent):

    snacks = ["chips", "nuts", "chocolate bar", "gummy bears", "apples", "ice"]
    fridge_ids = [60, 61, 62, 63, 64, 65, 66]
    fridge_content = {
        60: ["sausage", "chicken breast", "ground meat"],
        61: ["cucumber", "salad", "bell pepper"],
        62: ["salami", "bacon", "liver sausage"],
        63: ["gouda cheese", "parmesan cheese", "Camembert"],
        64: ["beer", "mate", "coca cola"],
        65: ["butter", "ketchup", "mustard"],
        66: ["olives", "lasagna", "eggs"],
    }
    grocery_list = ["bread", "tomato", "pasta", "water", "juice"]

    def __init__(self, **kwargs):
        super(KitchenAgent, self).__init__(**kwargs)

    @action
    def check_coffee_machine_status(self) -> str:
        """
        Returns the current status for the coffee machine.
        """
        return random.choice(["making coffee...", "unavailable", "available", "cleaning", "coffee ready!"])

    @action
    def get_snack_inventory(self) -> List[str]:
        """
        Returns a list of the available snacks.
        """
        return self.snacks

    @action
    def order_snack(self, item: str, amount: int = 1) -> bool:
        """
        Orders the given amount of a specific snack from the list of available snacks and returns
        true. The default amount is 1. If no snack was found by that name returns false.
        """
        return False if item.lower() not in self.snacks else True

    @action
    def schedule_cleaning(self, date: str) -> str:
        """
        Schedules a date for cleaning. Specify the date in the format (YYYY-MM-DD).
        """
        try:
            year, month, day = date.split("-")
            return f"A cleaning was scheduled on {date}"
        except ValueError:
            return f"Unable to create a cleaning appointment. Check if the date was correctly formatted (YYYY-MM-DD)."

    @action
    def reserve_fridge_space(self, space_id: int, duration: int) -> bool:
        """
        Reserves a space in the fridge for the given amount of time. The duration is given in days.
        """
        if space_id not in self.fridge_ids:
            return False
        return True

    @action
    def get_fridge_contents(self, space_id: int = -1) -> List[str]:
        """
        Returns a list of the contents in the fridge. If a space id is specified, only returns the
        contents of that space, otherwise returns all contents in the fridge.
        """
        if space_id == -1:
            return [x for v in self.fridge_content.values() for x in v]
        elif space_id in self.fridge_ids:
            return self.fridge_content[space_id]
        else:
            return []

    @action
    def get_fridge_space_ids(self) -> List[int]:
        """
        Returns a list of the fridge space ids.
        """
        return self.fridge_ids

    @action
    def report_kitchen_issue(self, issue_description: str) -> str:
        """
        Report an issue within the kitchen.
        """
        return "Your issue has been reported successfully!"

    @action
    def check_water_filter_status(self) -> str:
        """
        Returns the current status of the water filter.
        """
        return random.choice(["Clean", "Slightly used", "Dirty", "Dysfunctional"])

    @action
    def get_grocery_list(self) -> List[str]:
        """
        Returns the current grocery list.
        """
        return self.grocery_list

    @action
    def add_to_grocery_list(self, item: str) -> bool:
        """
        Adds an item to the grocery list. Returns false if the item is already on the grocery list.
        """
        if item in self.grocery_list:
            return False
        self.grocery_list.append(item)
        return True

    @action
    def remove_from_grocery_list(self, item: str) -> bool:
        """
        Removes an item from the grocery list. Returns false if item was not found
        """
        if item in self.grocery_list:
            self.grocery_list.remove(item)
            return True
        return False
