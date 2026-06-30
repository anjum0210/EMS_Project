from django.shortcuts import render
from django.utils import timezone
from employee.models import Employee
from department.models import Department
from designation.models import Designation
from leave_management.models import Leave
from attendance.models import Attendance
from django.contrib.auth.decorators import login_required



@login_required
def dashboard(request):
    today = timezone.now().date()

    # Employee Statistics
    total_employees = Employee.objects.count()
    active_employees = Employee.objects.filter(is_active=True).count()
    inactive_employees = Employee.objects.filter(is_active=False).count()

    # Department & Designation
    total_departments = Department.objects.count()
    total_designations = Designation.objects.count()

    # Leave Statistics
    pending_leaves = Leave.objects.filter(status='Pending').count()
    approved_leaves = Leave.objects.filter(status='Approved').count()
    rejected_leaves = Leave.objects.filter(status='Rejected').count()

    # Attendance Statistics
    present_today = Attendance.objects.filter(
        date=today,
        status='Present'
    ).count()

    absent_today = Attendance.objects.filter(
        date=today,
        status='Absent'
    ).count()

    late_today = Attendance.objects.filter(
        date=today,
        status='Late'
    ).count()

    # Recent Data
    recent_employees = Employee.objects.order_by('-id')[:5]
    recent_leaves = Leave.objects.order_by('-id')[:5]
    recent_attendance = Attendance.objects.order_by('-date')[:5]

    context = {
        'total_employees': total_employees,
        'active_employees': active_employees,
        'inactive_employees': inactive_employees,
        'total_departments': total_departments,
        'total_designations': total_designations,

        'pending_leaves': pending_leaves,
        'approved_leaves': approved_leaves,
        'rejected_leaves': rejected_leaves,

        'present_today': present_today,
        'absent_today': absent_today,
        'late_today': late_today,

        'recent_employees': recent_employees,
        'recent_leaves': recent_leaves,
        'recent_attendance': recent_attendance,
    }

    return render(request,'dashboard/dashboard.html', context)


