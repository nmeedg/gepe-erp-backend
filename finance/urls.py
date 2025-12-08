from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()

router.register(r'comptes', CompteViewSet)
router.register(r'categorie-budgets', CategorieBudgetViewSet)
router.register(r'budgets', BudgetViewSet)
router.register(r'type-recettes', TypeRecetteViewSet)
router.register(r'recettes', RecetteViewSet)
router.register(r'categorie-depenses', CategorieDepenseViewSet)
router.register(r'depenses', DepenseViewSet)
router.register(r'transfert-internes', TransfertInterneViewSet)

urlpatterns = [
    path('', include(router.urls)),
]