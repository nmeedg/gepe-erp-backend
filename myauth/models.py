# users/models.py
import pyotp
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    otp_secret = models.CharField(max_length=32, blank=True, null=True)
    is_2fa_enabled = models.BooleanField(default=False)

    def get_or_create_otp_secret(self):
        if not self.otp_secret:
            self.is_2fa_enabled = True
            self.otp_secret = pyotp.random_base32()
            self.save()
        return self.otp_secret

    def verify_otp(self, otp_code: str) -> bool:
        totp = pyotp.TOTP(self.otp_secret)
        return totp.verify(otp_code)