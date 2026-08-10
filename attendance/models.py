from django.db import models
from datetime import datetime, timedelta
from employee.models import Employee


class Attendance(models.Model):

    STATUS_CHOICES = (
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
        ('Half Day', 'Half Day'),
    )

    employee = models.ForeignKey( Employee, on_delete=models.CASCADE)

    date = models.DateField()

    check_in = models.TimeField( blank=True, null=True )

    check_out = models.TimeField( blank=True, null=True)

    working_hours = models.DurationField(blank=True,null=True)

    status = models.CharField( max_length=20, choices=STATUS_CHOICES, default='Present')

    remarks = models.TextField(blank=True,null=True)

    created_at = models.DateTimeField( auto_now_add=True)

    def save(self, *args, **kwargs):
    
        if self.check_in and self.check_out:
    
            check_in_dt = datetime.combine(self.date, self.check_in)
            check_out_dt = datetime.combine(self.date, self.check_out)

            self.working_hours = check_out_dt - check_in_dt

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.employee} - {self.date}"
    
    class Meta:
        unique_together = ('employee', 'date')
    ordering = ['-date']