from threading import Thread
from billing_app.services.email_service import send_invoice

def send_invoice_async(email, data):
    Thread(target=send_invoice, args=(email, data)).start()