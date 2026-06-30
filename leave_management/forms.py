from django import forms
from .models import LeaveType, Leave


class LeaveTypeForm(forms.ModelForm):
    class Meta:
        model = LeaveType
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


class LeaveForm(forms.ModelForm):
    class Meta:
        model = Leave
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"