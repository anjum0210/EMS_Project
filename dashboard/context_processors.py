def sidebar(request):
    
    if not request.user.is_authenticated:
        return {}

    if request.user.is_superuser or request.user.groups.filter(name="Admin").exists():
        sidebar = "includes/sidebar_admin.html"

    elif request.user.groups.filter(name="HR").exists():
        sidebar = "includes/sidebar_hr.html"

    elif request.user.groups.filter(name="Manager").exists():
        sidebar = "includes/sidebar_manager.html"

    elif request.user.groups.filter(name="Employee").exists():
        sidebar = "includes/sidebar_employee.html"

    else:
        sidebar = "includes/sidebar_manager.html"

    return {
        "sidebar": sidebar
    }