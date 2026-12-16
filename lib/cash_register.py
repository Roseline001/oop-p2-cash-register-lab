#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    # discount is optional - if none is given it starts at 0
    self._discount = 0              # safe default if an invalid discount is given
    self.discount = discount        # goes through the setter below
    self.total = 0
    self.items = []
    self.previous_transactions = []

  # Property: discount
  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    # discount must be a whole number from 0 to 100
    if isinstance(value, int) and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    # Add the cost to the total
    self.total += price * quantity
    # Add the item to the items list once for each unit bought
    for _ in range(quantity):
      self.items.append(item)
    # Record this transaction so it can be voided later
    self.previous_transactions.append(
      {"item": item, "price": price, "quantity": quantity}
    )

  def apply_discount(self):
    # Nothing to do if there is no discount or nothing has been bought
    if self.discount == 0 or not self.previous_transactions:
      print("There is no discount to apply.")
      return
    # Take the discount percentage off the total
    self.total = self.total - (self.total * self.discount / 100)
    # Show whole numbers without ".0" (e.g. $800 instead of $800.0)
    total = int(self.total) if self.total == int(self.total) else self.total
    print(f"After the discount, the total comes to ${total}.")

  def void_last_transaction(self):
    # Nothing to undo if no transactions exist
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return
    # Remove the last transaction from the list
    last = self.previous_transactions.pop()
    # Take its cost off the total (rounded to avoid tiny decimal errors)
    self.total = round(self.total - last["price"] * last["quantity"], 2)
    # Remove that item from the items list as many times as it was added
    for _ in range(last["quantity"]):
      self.items.remove(last["item"])
    # If everything has been voided, the total goes back to 0
    if not self.previous_transactions:
      self.total = 0.0
