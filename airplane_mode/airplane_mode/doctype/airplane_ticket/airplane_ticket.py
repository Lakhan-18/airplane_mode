import frappe
from frappe.model.document import Document


class AirplaneTicket(Document):

    def validate(self):
        # Your existing code - keep it!
        self.validate_seat_capacity()
        self.set_gate_number()

    def set_gate_number(self):
        if self.flight:
            gate = frappe.db.get_value(
                "Airplane Flight", self.flight, "gate_number"
            )
            self.gate_number = gate or ""

            seen = []
            unique_addons = []

            for row in self.add_ons:
                if row.item not in seen:
                    seen.append(row.item)
                    unique_addons.append(row)

            self.add_ons = unique_addons

            # Calculate Total Amount
            total = self.flight_price or 0
            for row in self.add_ons:
                total += row.amount or 0

            self.total_amount = total

    def validate_seat_capacity(self):
        if not self.flight:
            return

        # Get airplane capacity from flight
        airplane_name = frappe.db.get_value(
            "Airplane Flight", self.flight, "airplane"
        )

        capacity = frappe.db.get_value(
            "Airplane", airplane_name, "capacity"
        )

        if not capacity:
            return

        # Count existing tickets for this flight
        ticket_count = frappe.db.count(
            "Airplane Ticket",
            filters={
                "flight": self.flight,
                "name": ["!=", self.name],
                "docstatus": ["!=", 2]
            }
        )

        if ticket_count >= capacity:
            frappe.throw(
                f"Cannot create ticket! Flight {self.flight} is full. "
                f"Maximum capacity is {capacity} seats."
            )

    def before_insert(self):
        # Your existing code - keep it!
        import random

        num = random.randint(1, 99)
        letter = random.choice("ABCDE")
        self.seat = f"{num}{letter}"

    def on_submit(self):
        # Your existing code - keep it!
        if self.status != "Boarded":
            frappe.throw(
                "Ticket can only be submitted if Status is 'Boarded'"
            )

    def on_cancel(self):
        pass