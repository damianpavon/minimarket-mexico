from django import forms
from .models import ShippingAddress, PaymentMethod

class ShippingAddressForm(forms.ModelForm):
    class Meta:
        model = ShippingAddress
        fields = ['full_name', 'address_line_1', 'address_line_2', 'city', 'state', 'postal_code', 'country', 'phone', 'is_default']
        widgets = {
            'address_line_1': forms.TextInput(attrs={'placeholder': 'Calle y número'}),
            'address_line_2': forms.TextInput(attrs={'placeholder': 'Colonia, referencia'}),
            'city': forms.TextInput(attrs={'placeholder': 'Ciudad'}),
            'state': forms.TextInput(attrs={'placeholder': 'Estado'}),
            'postal_code': forms.TextInput(attrs={'placeholder': 'Código Postal'}),
            'country': forms.TextInput(attrs={'placeholder': 'País'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Teléfono'}),
        }

class PaymentMethodForm(forms.ModelForm):
    class Meta:
        model = PaymentMethod
        fields = ['payment_type', 'provider', 'last_four', 'is_default']
        widgets = {
            'last_four': forms.TextInput(attrs={'placeholder': 'Últimos 4 dígitos'}),
        }
