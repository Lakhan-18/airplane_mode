# Copyright (c) 2026, lakhan and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    columns = [
        {
            "label": "Add-On Type",
            "fieldname": "add_on_type",
            "fieldtype": "Link",
            "options": "Airplane Ticket Add-on Type",
            "width": 200
        },
        {
            "label": "Sold Count",
            "fieldname": "sold_count",
            "fieldtype": "Int",
            "width": 150
        }
    ]

    data = frappe.get_all(
        "Airplane Ticket Add-on Item",   # ← correct child table name
        fields=[
            "item as add_on_type",        # ← "item" is the field name
            "count(name) as sold_count"
        ],
        group_by="item",
        order_by="sold_count desc"
    )

    return columns, data