from django import forms
from django.contrib.auth.forms import AuthenticationForm


class OwnerLoginForm(AuthenticationForm):
    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if not user.is_superuser:
            raise forms.ValidationError(
                "Only the site owner can log in here.", code="invalid_login"
            )