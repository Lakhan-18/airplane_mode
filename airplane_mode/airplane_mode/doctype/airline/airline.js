// Copyright (c) 2026, lakhan and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airline", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Airline", {
    refresh(frm) {
        if (frm.doc.website) {
            frm.add_web_link(frm.doc.website, "Visit Website");
        }
    },
    website(frm) {
        frm.refresh();
    }
});