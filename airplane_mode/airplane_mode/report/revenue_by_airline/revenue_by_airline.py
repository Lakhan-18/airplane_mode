# Copyright (c) 2026, lakhan and contributors
# For license information, please see license.txt
import frappe

def execute(filters=None):
    columns = get_columns()
    data = get_data()
    chart = get_chart(data)
    summary = get_summary(data)
    return columns, data, None, chart, summary

def get_columns():
    return [
        {
            "label": "Airline",
            "fieldname": "airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": 200
        },
        {
            "label": "Revenue",
            "fieldname": "revenue",
            "fieldtype": "Currency",
            "width": 200
        }
    ]

def get_data():
    airlines = frappe.get_all("Airline", fields=["name"])
    data = []

    for airline in airlines:
        airplanes = frappe.get_all(
            "Airplane",
            filters={"airline": airline.name},
            fields=["name"]
        )
        airplane_names = [a.name for a in airplanes]

        revenue = 0
        if airplane_names:
            flights = frappe.get_all(
                "Airplane Flight",
                filters={"airplane": ["in", airplane_names]},
                fields=["name"]
            )
            flight_names = [f.name for f in flights]

            if flight_names:
                tickets = frappe.get_all(
                    "Airplane Ticket",
                    filters={
                        "flight": ["in", flight_names],
                        "docstatus": 1
                    },
                    fields=["total_amount"]
                )
                revenue = sum(t.total_amount or 0 for t in tickets)

        data.append({
            "airline": airline.name,
            "revenue": revenue
        })

    # NO total row here! ← removed
    return data

def get_chart(data):
    labels = [row["airline"] for row in data]
    values = [row["revenue"] for row in data]
    return {
        "data": {
            "labels": labels,
            "datasets": [{"values": values}]
        },
        "type": "donut",
        "title": "Revenue by Airline"
    }

def get_summary(data):
    total = sum(row["revenue"] for row in data)
    return [
        {
            "label": "Total Revenue",
            "value": total,
            "datatype": "Currency",
            "indicator": "green"
        }
    ]