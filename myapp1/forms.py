from django import forms
from .models import Item,Request
class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'e.g., Winter Jacket'}),
            'description': forms.Textarea(attrs={'placeholder': 'Brief description', 'rows': 3}),
            'location': forms.TextInput(attrs={'placeholder': 'City or Area'}),
        }
class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['requester_name', 'contact_number', 'is_anonymous']
        widgets = {
            'requester_name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_number': forms.TextInput(attrs={'class': 'form-control'}),
            'is_anonymous': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

# forms.py

from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['title', 'description', 'location', 'category', 'image']

