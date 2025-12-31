from django import forms

from .models import medicine


class medicineForm(forms.ModelForm):
    class Meta:
        model=medicine
        fields=('product_name','price','manufacture_date','produced_by')