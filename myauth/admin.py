from django.contrib import admin, messages
from django.contrib.auth.admin import UserAdmin
import io
from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import User
import pyotp
import qrcode
import base64
from django.utils.html import format_html

class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User
    list_display = [
        "email",
        "username",
        "is_staff",
        "is_active",
        "otp_secret",
        "is_2fa_enabled",
        "qr_code"
    ]
    list_filter = [
        "email",
        "username",
        "is_staff",
        "is_active",
    ]
    search_fields = ["email", "username"]
    ordering = ["email", "username"]
    filter_horizontal = []


    def qr_code(self,obj):
        try:
            if obj.is_2fa_enabled:
                secret = obj.otp_secret
                totp = pyotp.TOTP(secret)
                provisioning_uri = totp.provisioning_uri(name=obj.username,issuer_name="MyChurch")
                qr = qrcode.make(provisioning_uri)
                buffer = io.BytesIO()
                qr.save(buffer, format="PNG")
                encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")

                return format_html('<img src="data:image/png;base64,{}" style="max-height:100px;"/>',encoded)
            else:
                return "No image"
        except Exception as e:
            print(e)
            return "Error while displaying image"

    @admin.action(description="Enable 2FA")
    def enable_2fa_auth(self, request, queryset):
        try:
            queryset.update(otp_secret = pyotp.random_base32())
            updated_count = queryset.update(is_2fa_enabled=True)
            if updated_count > 0:
                messages.success(request, f"{updated_count} accounts updated.")
            else:
                messages.warning(request, "No account selected.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    @admin.action(description="Disable 2FA")
    def disable_2fa_auth(self, request, queryset):
        try:
            queryset.update(otp_secret = None)
            updated_count = queryset.update(is_2fa_enabled=False)
            if updated_count > 0:
                messages.success(request, f"{updated_count} accounts updated.")
            else:
                messages.warning(request, "No account selected.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    actions = [enable_2fa_auth, disable_2fa_auth]

admin.site.register(User, CustomUserAdmin)