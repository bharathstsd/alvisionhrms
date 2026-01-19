def get_menu(user):
    menu = []

    if not user.is_authenticated:
        return menu

    # 👷 EMPLOYEE LINKS (EVERYONE LOGGED-IN CAN SEE)
    menu.append({
        "label": "Dashboard",
        "url": "/employee/dashboard/",
        "icon": "🏠",
    })

    menu.append({
        "label": "Work Status",
        "url": "/attendance/work-status/",
        "icon": "📍",
    })

    menu.append({
        "label": "Documents",
        "url": "/employee/documents/",
        "icon": "📄",
    })

    menu.append({
        "label": "Profile",
        "url": "/employee/profile/",
        "icon": "👤",
    })

    # 👨‍💼 MANAGEMENT (staff OR superuser)
    if user.is_staff or user.is_superuser:
        menu.append({
            "label": "Management Dashboard",
            "url": "/management/dashboard/",
            "icon": "📊",
        })

        menu.append({
            "label": "Monthly PT",
            "url": "/management/monthly-pt/",
            "icon": "📅",
        })

    # 🔐 ADMIN ONLY
    if user.is_superuser:
        menu.append({
            "label": "Admin Panel",
            "url": "/admin/",
            "icon": "⚙️",
        })

    # 🚪 LOGOUT (EVERYONE)
    menu.append({
        "label": "Logout",
        "url": "/logout/",
        "icon": "🚪",
    })

    return menu
