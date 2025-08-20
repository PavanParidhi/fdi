from .models import Employer

def add_user_to_context(request):
    """
    This context processor makes the logged-in employer's data available
    to all templates.
    """
    # Get the user's email from the session if they are logged in.
    user_email = request.session.get('user_email')

    if user_email:
        try:
            # Fetch the full employer object from the database.
            employer = Employer.objects.get(email=user_email)
            # Return a dictionary with the employer object.
            # The key 'logged_in_user' can be used in any template.
            return {'logged_in_user': employer}
        except Employer.DoesNotExist:
            # If the user exists in the session but not the DB, return an empty dict.
            return {}

    # If no user is logged in, return an empty dictionary.
    return {}
from .models import Employer

def add_user_to_context(request):
    user_email = request.session.get('user_email')
    if user_email:
        try:
            employer = Employer.objects.get(email=user_email)
            return {'logged_in_user': employer}
        except Employer.DoesNotExist:
            return {}
    return {}