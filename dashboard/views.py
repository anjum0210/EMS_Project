from django.shortcuts import render
from django.utils import timezone
from datetime import datetime
from django.contrib.auth.decorators import login_required
from django.db.models import Count

from employee.models import Employee
from department.models import Department
from designation.models import Designation
from leave_management.models import Leave
from attendance.models import Attendance


@login_required
def dashboard(request):

    today = timezone.now().date()
    current_hour = datetime.now().hour

    if current_hour < 12:
        greeting = "Good Morning"
    elif current_hour < 17:
        greeting = "Good Afternoon"
    else:
        greeting = "Good Evening"

    # Logged-in Employee
    employee = Employee.objects.filter(
        user=request.user
    ).first()

    # Today's Attendance
    today_attendance = None

    if employee:
        today_attendance = Attendance.objects.filter(
            employee=employee,
            date=today
        ).first()

    # Employee Leave Summary
    pending_my_leaves = 0
    approved_my_leaves = 0
    rejected_my_leaves = 0
    recent_my_leaves = []

    if employee:

        pending_my_leaves = Leave.objects.filter(
            employee=employee,
            status="Pending"
        ).count()

        approved_my_leaves = Leave.objects.filter(
            employee=employee,
            status="Approved"
        ).count()

        rejected_my_leaves = Leave.objects.filter(
            employee=employee,
            status="Rejected"
        ).count()

        recent_my_leaves = Leave.objects.filter(
            employee=employee
        ).order_by("-applied_on")[:5]

    # Employee Statistics
    total_employees = Employee.objects.count()
    active_employees = Employee.objects.filter(
        is_active=True
    ).count()

    inactive_employees = Employee.objects.filter(
        is_active=False
    ).count()

    # Department Statistics
    total_departments = Department.objects.count()

    total_designations = Designation.objects.count()

    # Leave Statistics
    pending_leaves = Leave.objects.filter(
        status="Pending"
    ).count()

    approved_leaves = Leave.objects.filter(
        status="Approved"
    ).count()

    rejected_leaves = Leave.objects.filter(
        status="Rejected"
    ).count()

    # Attendance Statistics
    present_today = Attendance.objects.filter(
        date=today,
        status="Present"
    ).count()

    absent_today = Attendance.objects.filter(
        date=today,
        status="Absent"
    ).count()

    late_today = Attendance.objects.filter(
        date=today,
        status="Late"
    ).count()

    # Recent Data
    recent_employees = Employee.objects.order_by("-id")[:5]

    recent_leaves = Leave.objects.select_related(
        "employee",
        "leave_type"
    ).order_by("-applied_on")[:5]

    recent_attendance = Attendance.objects.order_by(
        "-date"
    )[:5]

    # Department Pie Chart
    department_data = Department.objects.annotate(
        total=Count("employee")
    )

    department_labels = [
        d.name for d in department_data
    ]

    department_counts = [
        d.total for d in department_data
    ]

    context = {
        "employee": employee,
        "greeting": greeting,
        "today": today,

        "employee": employee,
        "today_attendance": today_attendance,

        "pending_my_leaves": pending_my_leaves,
        "approved_my_leaves": approved_my_leaves,
        "rejected_my_leaves": rejected_my_leaves,
        "recent_my_leaves": recent_my_leaves,

        "total_employees": total_employees,
        "active_employees": active_employees,
        "inactive_employees": inactive_employees,

        "total_departments": total_departments,
        "total_designations": total_designations,

        "pending_leaves": pending_leaves,
        "approved_leaves": approved_leaves,
        "rejected_leaves": rejected_leaves,

        "present_today": present_today,
        "absent_today": absent_today,
        "late_today": late_today,

        "recent_employees": recent_employees,
        "recent_leaves": recent_leaves,
        "recent_attendance": recent_attendance,

        "department_labels": department_labels,
        "department_counts": department_counts,
    }

    if request.user.is_superuser or request.user.groups.filter(name="Admin").exists():
        return render(
            request,
            "dashboard/admin_dashboard.html",
            context
        )

    elif request.user.groups.filter(name="HR").exists():
        return render(
            request,
            "dashboard/hr_dashboard.html",
            context
        )

    elif request.user.groups.filter(name="Employee").exists():
        return render(
            request,
            "dashboard/employee_dashboard.html",
            context
        )

    return render(
        request,
        "dashboard/manager_dashboard.html",
        context
    )

@login_required
def hr_profile(request):

    employee = get_object_or_404( Employee, user=request.use)

    return render(
        request,
        "dashboard/hr_profile.html",
        {
            "employee": employee
        }
    )