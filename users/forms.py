from django import forms
from django.contrib.auth.models import User, Group


class UserForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput()
    )

    group = forms.ModelChoiceField(
        queryset=Group.objects.all()
    )

    class Meta:
        model = User

        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password',
            'is_active'
        ]

    def save(self, commit=True):

        user = super().save(commit=False)

        user.set_password(
            self.cleaned_data['password']
        )

        if commit:

            user.save()

            user.groups.clear()

            user.groups.add(
                self.cleaned_data['group']
            )

        return user