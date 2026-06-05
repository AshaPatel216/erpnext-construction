import frappe

def validate_progress(doc, method):
    if doc.manpower_count and doc.manpower_count < 0:
        frappe.throw("Manpower Count cannot be negative")

    if doc.progress_percent and doc.progress_percent > 100:
        frappe.throw("Progress % cannot exceed 100")

    if doc.progress_percent == 100:
        doc.status = "Completed"