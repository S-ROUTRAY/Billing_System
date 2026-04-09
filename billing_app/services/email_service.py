from django.core.mail import send_mail

def send_invoice(email, data):
    message = f"Total: {data['total']}\nPaid: {data['paid']}"
    
    send_mail(
        subject="Invoice",
        message=message,
        from_email="your@email.com",
        recipient_list=[email]
    )