from billing_app.models import Denomination

def calculate_change(balance):
    denominations = Denomination.objects.all().order_by('-value')
    result = {}

    for d in denominations:
        count = balance // d.value
        if count > 0:
            result[d.value] = int(count)
            balance -= d.value * count

    return result