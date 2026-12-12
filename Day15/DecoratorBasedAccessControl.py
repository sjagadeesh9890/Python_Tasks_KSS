# Scenario:Restrict access to certain functions.
'''Task:
●
Create a decorator to check user role
●
Use condition inside decorator
●
Apply decorator to multiple functions
●
Store roles in a dictionary'''


from functools import wraps

roles = {"asha": "admin", "ravi": "viewer"}


def require_role(required_role):
    def decorator(function):
        @wraps(function)
        def wrapper(username, *args, **kwargs):
            if roles.get(username) != required_role:
                print(f"Access denied for {username}")
                return None

            return function(username, *args, **kwargs)

        return wrapper

    return decorator


@require_role("admin")
def edit_report(username):
    print(f"{username} can edit the report.")


@require_role("viewer")
def view_report(username):
    print(f"{username} can view the report.")


edit_report("asha")
edit_report("ravi")
view_report("ravi")
