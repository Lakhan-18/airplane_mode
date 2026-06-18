// Copyright (c) 2026, lakhan and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airplane Ticket", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Airplane Ticket", {
    refresh(frm) {
        // Add "Assign Seat" button
        frm.add_custom_button(__("Assign Seat"), function() {

            // Show dialog with input field
            let dialog = new frappe.ui.Dialog({
                title: "Assign Seat",
                fields: [
                    {
                        label: "Seat Number",
                        fieldname: "seat_number",
                        fieldtype: "Data",
                        reqd: 1,        // mandatory
                    }
                ],
                primary_action_label: "Assign",
                primary_action(values) {
                    // Set the seat value in form
                    frm.set_value("seat", values.seat_number);
                    dialog.hide();
                    frappe.show_alert({
                        message: `Seat ${values.seat_number} assigned!`,
                        indicator: "green"
                    });
                }
            });

            dialog.show();
        });
    }
});
