from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from django.shortcuts import redirect

from .services import MicrosoftOAuthService
from .serializers import OAuthCallbackSerializer


class MicrosoftLoginAPIView(APIView):
    """
    Redirects user to Microsoft login page
    """

    authentication_classes = []
    permission_classes = []

    def get(self, request):
        auth_url = (
            "https://login.microsoftonline.com/common/oauth2/v2.0/authorize"
            f"?client_id={settings.AZURE_CLIENT_ID}"
            "&response_type=code"
            f"&redirect_uri={settings.AZURE_REDIRECT_URI}"
            "&response_mode=query"
            "&scope=openid profile email Mail.Read Mail.Send"
        )
        return redirect(auth_url)


class MicrosoftCallbackAPIView(APIView):
    """
    Handles Microsoft OAuth callback
    """

    authentication_classes = []
    permission_classes = []

    def get(self, request):
        serializer = OAuthCallbackSerializer(data=request.GET)

        if not serializer.is_valid():
            return Response(
                {"error": "Invalid callback payload"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        code = serializer.validated_data["code"]

        token_data = MicrosoftOAuthService.exchange_code_for_token(code)

        # Securely store token in Django session
        request.session["access_token"] = token_data["access_token"]
        request.session["expires_in"] = token_data["expires_in"]

        return Response(
            {"message": "Login successful"},
            status=status.HTTP_200_OK,
        )