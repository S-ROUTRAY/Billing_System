from django import forms


class BillingForm(forms.Form):
    email = forms.EmailField()
    paid_amount = forms.FloatField(min_value=0)


class ItemForm(forms.Form):
    product_id = forms.CharField(max_length=50)
    quantity = forms.IntegerField(min_value=1)