from django.db import models
import uuid
from django.core.validators import MinValueValidator
from immaterial.models import *

class TimeStampedModel(models.Model):
    """Abstract base class that adds created_at and updated_at fields to models."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Compte(TimeStampedModel):
    TYPE_COMPTE = [
        ('COURANT', 'Compte courant'),
        ('EPARGNE', 'Compte épargne')
    ]
    
    numero = models.CharField(max_length=50, unique=True)
    banque = models.CharField(max_length=100, blank=True, null=True)
    type_compte = models.CharField(max_length=20, choices=TYPE_COMPTE)
    solde = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    justificatif = models.FileField(upload_to='comptes/justificatifs/', null=True, blank=True)
    description = models.TextField()
    
    def __str__(self):
        return f"{self.numero} - {self.banque}"

class CategorieBudget(TimeStampedModel):
    """Catégories pour le budget (ex: Entretien, Salaires, etc.)"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.nom

class Budget(TimeStampedModel):
    TYPE_BUDGET = [
        ('PREVISIONNEL', 'Prévisionnel'),
        ('REALISE', 'Réalisé'),
        ('RECTIFICATIF', 'Rectificatif'),
    ]
    
    annee = models.IntegerField()
    type_budget = models.CharField(max_length=20, choices=TYPE_BUDGET)
    categorie = models.ForeignKey(CategorieBudget, on_delete=models.CASCADE)
    titre = models.CharField(max_length=200)
    montant_prevue = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    montant_realise = models.DecimalField(max_digits=12, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    compte = models.ForeignKey(Compte, on_delete=models.CASCADE, null=True, related_name="budgets")


    class Meta:
        unique_together = ['annee', 'categorie', 'titre']
        ordering = ['-annee', 'categorie__nom']
    
    def __str__(self):
        return f"Budget {self.annee} - {self.categorie.nom} - {self.titre}"
    
    @property
    def ecart(self):
        return self.montant_prevue - self.montant_realise
    
    @property
    def taux_realisation(self):
        if self.montant_prevue == 0:
            return 0
        return (self.montant_realise / self.montant_prevue) * 100


class TypeRecette(models.Model):
    """Types de recettes (Quêtes, Dons, Subventions, etc.)"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.nom

class Recette(TimeStampedModel):
    STATUT_RECETTE = [
        ('EN_ATTENTE', 'En attente'),
        ('CONFIRME', 'Confirmé'),
        ('ANNULE', 'Annulé'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    type_recette = models.ForeignKey(TypeRecette, on_delete=models.CASCADE)
    date = models.DateField()
    donateur = models.ForeignKey(Personne, on_delete=models.CASCADE, null=True,)
    montant = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    description = models.TextField()
    statut = models.CharField(max_length=20, choices=STATUT_RECETTE, default='CONFIRME')
    justificatif = models.FileField(upload_to='recettes/justificatifs/', null=True, blank=True)
    compte = models.ForeignKey(Compte, on_delete=models.CASCADE, null=True, related_name="recettes")
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE, null=True, related_name="recettes")
    affectation = models.CharField(max_length=200, help_text="Affectation spécifique ")

    extra=models.TextField()
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"Recette {self.id} - {self.montant}"

class CategorieDepense(models.Model):
    """Catégories de dépenses"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    budget_max_annuel = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    def __str__(self):
        return self.nom


class Depense(TimeStampedModel):
    STATUT_DEPENSE = [
        ('BROUILLON', 'Brouillon'),
        ('SOUMIS', 'Soumis'),
        ('APPROUVE', 'Approuvé'),
        ('REJETE', 'Rejeté'),
        ('PAYE', 'Payé'),
    ]
    
    MODE_PAIEMENT = [
        ('ESPECES', 'Espèces'),
        ('CHEQUE', 'Chèque'),
        ('VIREMENT', 'Virement'),
        ('CARTE', 'Carte bancaire'),
        ('Mobile', 'Mobile Money'),
    ]
    
    reference = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    categorie = models.ForeignKey(CategorieDepense, on_delete=models.CASCADE)
    type_depense = models.CharField(max_length=100)
    montant = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    date = models.DateField()
    date_paiement = models.DateField(null=True, blank=True)
    mode_paiement = models.CharField(max_length=20, choices=MODE_PAIEMENT)
    beneficiaire = models.ForeignKey(Personne, on_delete=models.CASCADE, related_name='depenses_beneficiaires')
    justification = models.TextField()
    facture = models.FileField(upload_to='depenses/factures/', null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_DEPENSE, default='BROUILLON')
    compte = models.ForeignKey(Compte, on_delete=models.CASCADE, related_name="depenses")
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE)
    description = models.TextField()
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"Dépense {self.reference} - {self.montant}"

class TransfertInterne(TimeStampedModel):
    """Transferts entre comptes de la même paroisse"""
    reference = models.CharField(max_length=100, unique=True)
    compte_source = models.ForeignKey(Compte, on_delete=models.CASCADE, related_name='transferts_sortants')
    compte_destination = models.ForeignKey(Compte, on_delete=models.CASCADE, related_name='transferts_entrants')
    montant = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    date = models.DateField()
    motif = models.TextField()
    
    def __str__(self):
        return f"Transfert {self.reference} - {self.montant}"
