from rest_framework import serializers
from .models import *

class CompteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Compte
        fields = "__all__"

class CategorieBudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategorieBudget
        fields = "__all__"

class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = "__all__"

class TypeRecetteSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypeRecette
        fields = "__all__"

class RecetteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recette
        fields = "__all__"


class CategorieDepenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategorieDepense
        fields = "__all__"


class DepenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Depense
        fields = "__all__"


class TransfertInterneSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransfertInterne
        fields = "__all__"