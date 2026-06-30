from django.db import models

# Create your models here.
from django.db import models
from department.models import Department
from designation.models import Designation
from django.contrib.auth.models import User

class Employee(models.Model):
    profile_picture = models.ImageField(
        upload_to='employees/',
        blank=True,
        null=True
    )

    employee_id = models.CharField( max_length=20, unique=True)
    
    user = models.OneToOneField(User,on_delete=models.CASCADE,null=True,blank=True)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    )

    gender = models.CharField(max_length=10, choices=GENDER_CHOICES )

    date_of_birth = models.DateField()
    joining_date = models.DateField()

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    designation = models.ForeignKey(
        Designation,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    address = models.TextField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField( auto_now_add=True)

    updated_at = models.DateTimeField( auto_now=True)


    def __str__(self):
        
        return f'{self.employee_id} - {self.first_name} {self.last_name}'