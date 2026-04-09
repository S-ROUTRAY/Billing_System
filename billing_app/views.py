from django.shortcuts import render
from billing_app.services.billing_service import calculate_bill
from billing_app.services.denomination_service import calculate_change
from billing_app.tasks import send_invoice_async
from billing_app.models import Customer, Purchase, PurchaseItem, Product
from .forms import BillingForm


def create_bill(request):
    print("METHOD:", request.method)

    if request.method == "POST":
        print("POST DATA:", request.POST)   # DEBUG 1

        form = BillingForm(request.POST)

        if not form.is_valid():
            print("FORM ERRORS:", form.errors)   # DEBUG 2
            return render(request, "form.html", {"form": form})

        email = form.cleaned_data['email']
        paid_amount = form.cleaned_data['paid_amount']

        items = []
        for key in request.POST:
            if key.startswith("product_id"):
                index = key.split("_")[-1]
                product_id = request.POST.get(f"product_id_{index}")
                quantity = int(request.POST.get(f"quantity_{index}") or 0)

                items.append({
                    "product_id": product_id,
                    "quantity": quantity
                })

        print("ITEMS:", items)   # DEBUG 3

        if not items:
            print("NO ITEMS FOUND")   # DEBUG 4
            return render(request, "form.html", {"error": "No products added"})

        try:
            total, details, total_without_tax, total_tax, rounded_value, balance_calc, denominations = calculate_bill(items)
            print("TOTAL:", total)   # DEBUG 5
        except Exception as e:
            print("ERROR IN BILLING:", e)   # DEBUG 6
            return render(request, "form.html", {"error": str(e)})

        balance = paid_amount - rounded_value

        if balance < 0:
            balance = 0

        denominations = calculate_change(int(balance))

        customer, _ = Customer.objects.get_or_create(email=email)

        purchase = Purchase.objects.create(
            customer=customer,
            total_amount=total,
            paid_amount=paid_amount
        )

        for d in details:
            product = Product.objects.get(name=d["product"])
            PurchaseItem.objects.create(
                purchase=purchase,
                product=product,
                quantity=d["quantity"],
                price=d["unit_price"],   # ✅ FIXED
                tax=d["tax"]
                    )

        send_invoice_async(email, {"total": total, "paid": paid_amount})

        print("RENDERING BILL PAGE")   # DEBUG 7

        return render(request, "bill.html", {
            "email": email,
            "details": details,
            "total": total,
            "total_without_tax": total_without_tax,
            "total_tax": total_tax,
            "rounded_value": rounded_value,
            "balance": balance,
            "denominations": denominations,
            "paid_amount": paid_amount
        })

    return render(request, "form.html")


def purchase_history(request, email):
    purchases = Purchase.objects.filter(customer__email=email)
    return render(request, "history.html", {"purchases": purchases})


