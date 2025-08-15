from typing import List, Optional, Dict, Union

from pydantic import BaseModel
from opaca import AbstractAgent, action


class CustomerAgent(AbstractAgent):

    class Order(BaseModel):
        id: str
        item: str
        amount: int

    orders: Dict[str, Order] = {
        'id-457132': Order(id='id-457132', item='blue paint', amount=1),
        'id-457133': Order(id='id-457133', item='green paint', amount=1),
        'id-457134': Order(id='id-457134', item='chair', amount=4),
        'id-457135': Order(id='id-457135', item='table', amount=1),
    }
    cr_id: int = 457136

    def __init__(self, **kwargs):
        super(CustomerAgent, self).__init__(**kwargs)

    @action
    def make_order(self, item: str, amount: int = 1) -> str:
        """
        Creates an order for the given amount of the specified item. Default amount is 1.
        """
        self.orders[f'id-{self.cr_id - 1}'] = self.Order(id=f'id-{self.cr_id - 1}', item=item, amount=amount)
        self.cr_id += 1
        return f'id-{self.cr_id - 1}'

    @action
    def make_orders(self, items: List[str], amounts: Optional[List[int]]) -> List[str]:
        """
        Creates multiple orders. Takes in a list of items and a list of the same length with
        their amounts. The order of both input lists has to be the same. The order determines the
        amount for the item. If no amount list was given, sets the amount for each item to 1.
        Returns the order ids as a list in the same order as the input lists. If an error occurred,
        returns -1 for the order with the error.
        """
        ids_ = []
        for i in range(0, len(items)):
            ids_.append(self.make_order(items[i], amounts[i] if amounts is not None else 1))
        return ids_

    @action
    def get_order(self, order_id: str) -> Union[Order, str]:
        """
        Gets an existing order by the given order id.
        """
        return self.orders[order_id] if order_id in self.orders.keys() else "No order found by this order id!"

    @action
    def get_all_orders(self) -> List[Order]:
        """
        Get all existing orders.
        """
        return [*self.orders.values()]

    @action
    def cancel_order(self, order_id: int) -> bool:
        """
        Cancel an existing order. Returns true if an order was cancelled.
        """
        for k in self.orders.keys():
            if k == order_id:
                del self.orders[k]
                return True
        return False

    @action
    def add_order(self, order: Order) -> str:
        """
        Adds an already existing order to the list of orders. This should only be used if you
        already have an order id.
        """
        o = self.Order(id=order['id'], item=order['item'], amount=order['amount'] if order['amount'] is not None else 1)
        try:
            _, o_id = o.id.split('-')
        except ValueError:
            return "Invalid order id format. Order id must be in the format 'id-123456'.\n"
        if o.id in self.orders.keys():
            return "Order with this id already exists.\n"
        self.orders[o.id] = o
        return (f"Added Order with:"
                f"id: {o.id}, "
                f"item: {o.item}, "
                f"amount: {o.amount}\n")

    @action
    def add_orders(self, orders: List[Order]) -> str:
        """
        Adds multiple existing orders to the list of orders. This should only be used if you
        already have an order id.
        """
        out = ''
        for order in orders:
            out += self.add_order(order)
        return out
