from django import  forms
from .models import Products
class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = ['name','category','description','price']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
        }
