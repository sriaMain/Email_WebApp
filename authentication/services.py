import requests
from django.conf import settings

TOKEN_URL = (
    f"https://login.microsoftonline.com/"
    f"{settings.AZURE_TENANT_ID}/oauth2/v2.0/token"
)

class MicrosoftOAuthService:
    """
    Handles communication with Microsoft OAuth endpoints
    """

    @staticmethod
    def exchange_code_for_token(code: str) -> dict:
        payload = {
            "client_id": settings.AZURE_CLIENT_ID,
            "client_secret": settings.AZURE_CLIENT_SECRET,
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": settings.AZURE_REDIRECT_URI,
            "scope": "openid profile email Mail.Read Mail.Send",
        }

        response = requests.post(TOKEN_URL, data=payload, timeout=10)
        response.raise_for_status()
        return response.json()