import html


def create_user_profile_html(name, email, bio):
    """
    Insert a user's name, email, and bio into a simple HTML structure.
    
    Args:
        name (str): The user's name
        email (str): The user's email address
        bio (str): The user's bio
    
    Returns:
        str: HTML string with user profile information
    """
    escaped_name = html.escape(name, quote=True)
    escaped_email = html.escape(email, quote=True)
    escaped_bio = html.escape(bio, quote=True)

    html = f"""
    <div class="user-profile">
        <h1>{escaped_name}</h1>
        <p class="email"><strong>Email:</strong> {escaped_email}</p>
        <p class="bio"><strong>Bio:</strong> {escaped_bio}</p>
    </div>
    """
    return html.strip()
