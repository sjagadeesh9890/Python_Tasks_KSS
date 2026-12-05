# A web application wants to ensure that users are authenticated before accessingsensitive functions. Create a decorator that checks whether the user is logged in before allowing access to a function.
from functools import wraps


def login_required(function):
    @wraps(function)
    def wrapper(user, *args, **kwargs):
        if not user["logged_in"]:
            print("Access denied. Please log in.")
            return
        return function(user, *args, **kwargs)

    return wrapper


@login_required
def view_dashboard(user):
    print(f"Welcome to the dashboard, {user['name']}.")


view_dashboard({"name": "Anu", "logged_in": False})
view_dashboard({"name": "Anu", "logged_in": True})
