from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.http import HttpResponse
from rest_framework import generics, permissions
from rest_framework_simplejwt.tokens import RefreshToken
import pyotp
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate
import qrcode
import io


class HealthCheckView(APIView):
    permission_classes = (IsAuthenticated, )

    def get(self, request):
        content = {'detail': 'Server is good, and you authenticated'}
        return Response(content)


class Enable2FAView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        secret =user.get_or_create_otp_secret()

        totp = pyotp.TOTP(secret)
        provisioning_uri = totp.provisioning_uri(
            name=user.username,
            issuer_name="MyChurch"
        )

        return Response({
            "secret": secret,
            "provisioning_uri": provisioning_uri
        })

class GenerateQRView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        secret = request.user.get_or_create_otp_secret()
        totp = pyotp.TOTP(secret)
        provisioning_uri = totp.provisioning_uri(
            name=request.user.username,
            issuer_name="MyChurch"
        )

        # Générer QR Code
        qr = qrcode.make(provisioning_uri)
        buffer = io.BytesIO()
        qr.save(buffer, format="PNG")

        return HttpResponse(buffer.getvalue(), content_type="image/png")


class Disable2FAView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        user.is_2fa_enabled = False
        user.otp_secret = None
        user.save()

        return Response({"message": "2FA désactivée avec succès."})


class VerifyTOTPView(generics.GenericAPIView):
    permission_classes = []

    def post(self, request):
        username = request.data.get("username")
        otp = request.data.get("otp")
        if not username or not otp:
            return Response({"detail": "Identifiants manquants."})
        
        user = get_user_model().objects.get(username=username)
        is_verified = user.verify_otp(otp)
        if not is_verified:
            return Response({"detail": "OTP invalide."}, status=400)

        refresh = RefreshToken.for_user(user)
        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        })


class LoginView(APIView):
    permission_classes = []
    
    def post(self, request):
        identifier = request.data.get("username")
        password = request.data.get("password")

        if not identifier or not password:
            return Response({"detail": "Identifiants manquants."}, status=400)

        user = get_user_model().objects.filter(username=identifier).first()

        if not user:
            return Response({"detail": "Utilisateur introuvable."}, status=400)
        
        user = authenticate(request, username=user.username, password=password)
        if not user:
            return Response({"detail": "Mot de passe incorrect."}, status=400)

        if not user.is_2fa_enabled:
            refresh = RefreshToken.for_user(user)
            return Response({
                "2fa_required": False,
                "refresh": str(refresh),
                "access": str(refresh.access_token),
            })

        return Response({
            "2fa_required": True,
            "detail": "Veuillez entrer le code 2FA généré par votre application Authentification.",
            "username": user.username,
        })