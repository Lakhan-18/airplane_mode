import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirplaneFlight(WebsiteGenerator):

    def on_update(self):
        # Trigger background job when gate number changes
        if self.has_value_changed("gate_number"):
            frappe.enqueue(
                update_ticket_gate_numbers,
                queue="default",
                flight_name=self.name,
                gate_number=self.gate_number
            )

    def on_submit(self):
        # Mark flight as completed when submitted
        self.db_set("status", "Completed")


def update_ticket_gate_numbers(flight_name, gate_number):
    """Background job to update gate number in all tickets"""

    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={
            "flight": flight_name,
            "docstatus": ["!=", 2]  # not cancelled
        },
        fields=["name"]
    )

    for ticket in tickets:
        frappe.db.set_value(
            "Airplane Ticket",
            ticket.name,
            "gate_number",
            gate_number
        )

    frappe.db.commit()

    frappe.logger().info(
        f"Updated gate number to {gate_number} for {len(tickets)} tickets"
    )