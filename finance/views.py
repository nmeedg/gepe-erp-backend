from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import *
from .serializers import *


class CompteViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Compte.objects.all()
    serializer_class = CompteSerializer

    

class CategorieBudgetViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = CategorieBudget.objects.all()
    serializer_class = CategorieBudgetSerializer

class BudgetViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Budget.objects.all()
    serializer_class = BudgetSerializer

class TypeRecetteViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = TypeRecette.objects.all()
    serializer_class = TypeRecetteSerializer


class RecetteViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Recette.objects.all()
    serializer_class = RecetteSerializer


class CategorieDepenseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = CategorieDepense.objects.all()
    serializer_class = CategorieDepense

    
class DepenseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = Depense.objects.all()
    serializer_class = DepenseSerializer

class TransfertInterneViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = TransfertInterne.objects.all()
    serializer_class = TransfertInterneSerializer