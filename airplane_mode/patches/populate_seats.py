import frappe
import random

def execute():
    tickets = frappe.get_all("Airplane Ticket", filters={"seat": ""}, fields=["name"])
    for t in tickets:
        num = random.randint(1, 99)
        letter = random.choice("ABCDE")
        seat = f"{num}{letter}"
        frappe.db.set_value("Airplane Ticket", t.name, "seat", seat)
    frappe.db.commit()