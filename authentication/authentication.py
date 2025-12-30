import time
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed


class MicrosoftSessionAuthentication(BaseAuthentication):
    """
    Authenticates user based on Microsoft OAuth access token
    stored in Django session.
    """

    def authenticate(self, request):
        access_token = request.session.get("access_token")
        expires_in = request.session.get("expires_in")
        login_time = request.session.get("login_time")

        if not access_token:
            raise AuthenticationFailed("User not authenticated")

        # First login — store login_time
        if not login_time:
            request.session["login_time"] = int(time.time())
            return (None, None)

        # Token expiry validation
        if expires_in:
            current_time = int(time.time())
            if current_time > login_time + int(expires_in):
                request.session.flush()
                raise AuthenticationFailed("Session expired")

        return (None, None)
