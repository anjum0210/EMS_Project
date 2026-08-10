from django import forms
from .models import Employee
from leave_management .models import Leave


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })

            self.fields['is_active'].widget.attrs.update({
                'class': 'form-check-input'
            })




class LeaveForm(forms.ModelForm):

    class Meta:
        model = Leave
        fields = ['leave_type', 'start_date', 'end_date', 'reason']

        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }