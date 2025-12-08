from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenVerifyView

urlpatterns = [
    path('health/', HealthCheckView.as_view(), name='health_check'),
    path("login/", LoginView.as_view(), name="login"),
    path("2fa/verify/", VerifyTOTPView.as_view(), name="2fa-verify"),
    path("2fa/enable/", Enable2FAView.as_view(), name="2fa-enable"),
    path("2fa/disable/", Disable2FAView.as_view(), name="2fa-disable"),
    path("2fa/qr/", GenerateQRView.as_view(), name="2fa-qr"),
    path("token/verify/", TokenVerifyView.as_view(), name="token-verify"),
]