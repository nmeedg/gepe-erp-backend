from django.contrib import admin

from .models import *

admin.site.register(Compte)
admin.site.register(CategorieBudget)
admin.site.register(CategorieDepense)
admin.site.register(Budget)
admin.site.register(Depense)
admin.site.register(TransfertInterne)
admin.site.register(Recette)
admin.site.register(TypeRecette)
