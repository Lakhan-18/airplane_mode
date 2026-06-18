// Copyright (c) 2026, lakhan and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Shop", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Shop", {
    refresh(frm) {
        // Filter shop types to only show enabled ones
        frm.set_query("shop_type", function() {
            return {
                filters: {
                    "enabled": 1
                }
            };
        });
    }
});