from django.contrib import admin
from billing_app.models import *

# Register your models here.
admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Purchase)
admin.site.register(PurchaseItem)
admin.site.register(Denomination)
