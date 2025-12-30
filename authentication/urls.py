from django.urls import path
from .views import MicrosoftLoginAPIView, MicrosoftCallbackAPIView

urlpatterns = [
    path("login/", MicrosoftLoginAPIView.as_view(), name="ms_login"),
    path("callback/", MicrosoftCallbackAPIView.as_view(), name="ms_callback"),
]