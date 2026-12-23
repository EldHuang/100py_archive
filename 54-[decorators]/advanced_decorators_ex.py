class User:
    def __init__(self, name):
        self.name = name
        self.is_logged_in = False

def is_authenticated_decorator(function):
    def wrapper(*args):
        if args[0].is_logged_in:
            function(args[0])
    return wrapper

def create_blog_post(user):
    print(f"This is {user.name}'s new blog post.")

create_blog_post = is_authenticated_decorator(create_blog_post)

new_user = User("Eldridge")
new_user.is_logged_in = False

create_blog_post(new_user)