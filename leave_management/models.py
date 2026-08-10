from django.db import models
from employee.models import Employee
from django.contrib.auth.decorators import login_required

class LeaveType(models.Model):
    name = models.CharField(max_length=100)
    total_days = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Leave(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    leave_type = models.ForeignKey(LeaveType, on_delete=models.CASCADE)

    start_date = models.DateField()
    end_date = models.DateField()

    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    applied_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee} - {self.leave_type}"
    

    
@login_required
def edit_leave(request, pk):

    employee = get_object_or_404(Employee, user=request.user)

    leave = get_object_or_404(
        Leave,
        pk=pk,
        employee=employee
    )

    if leave.status != "Pending":
        messages.error(
            request,
            "Only pending leave requests can be edited."
        )
        return redirect("my_leaves")

    form = LeaveForm(
        request.POST or None,
        instance=leave
    )

    if form.is_valid():
        form.save()

        messages.success(
            request,
            "Leave updated successfully."
        )

        return redirect("my_leaves")

    context = {
        "form": form,
        "leave": leave
    }

    return render(
        request,
        "employee/edit_leave.html",
        context
    )