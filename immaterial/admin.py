from django.contrib import admin
from .models import *

admin.site.register(Personne)
admin.site.register(SavoirConnaissance)
admin.site.register(Employe)
admin.site.register(Organisation)
admin.site.register(MembreOrganisation)
admin.site.register(Evenement)