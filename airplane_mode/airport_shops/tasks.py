import frappe

def send_rent_reminders():
    # Check if reminders are enabled
    settings = frappe.get_single("Shop Settings")
    if not settings.enable_rent_reminders:
        return

    # Get all occupied shops
    shops = frappe.get_all(
        "Shop",
        filters={"status": "Occupied"},
        fields=["name", "shop_name", "tenant_name",
                "tenant_email", "rent_amount"]
    )

    for shop in shops:
        if shop.tenant_email:
            frappe.sendmail(
                recipients=[shop.tenant_email],
                subject="Rent Due Reminder",
                message=f"""
                Dear {shop.tenant_name},
                
                This is a reminder that your rent of 
                {shop.rent_amount} is due for {shop.shop_name}.
                
                Please make the payment at your earliest convenience.
                
                Regards,
                Airport Authority
                """
            )