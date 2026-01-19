from .menu import get_menu

def menu_context(request):
    user = request.user
    return {
        "menu_items": get_menu(user)
    }
