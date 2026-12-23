import hashlib
from urllib.parse import urlencode


def generate_gravatar_url(email: str, size: int = 100, default: str = "identicon") -> str:
    """
    Generates a secure Gravatar avatar URL for a given email address.

    Parameters:
        email (str): The user's email address.
        size (int): The height and width of the image in pixels (1 to 2048).
        default (str): The fallback style if the email has no Gravatar
                       (e.g., 'identicon', 'monsterid', 'wavatar', 'retro', 'robohash').
    """
    # 1. Clean and encode the email to bytes as required by Gravatar
    email_encoded = email.strip().lower().encode('utf-8')

    # 2. Generate the SHA256 hash of the email
    email_hash = hashlib.sha256(email_encoded).hexdigest()

    # 3. Construct and urlencode the optional parameters
    query_params = urlencode({
        's': str(size),
        'd': default
    })

    # 4. Return the fully formed secure URL
    return f"https://www.gravatar.com/avatar/{email_hash}?{query_params}"


# Example Usage:
user_email = "eldridge.python@gmail.com"
avatar_url = generate_gravatar_url(user_email, size=200, default="retro")

print("Your Gravatar URL:")
print(avatar_url)