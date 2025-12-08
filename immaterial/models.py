from django.db import models
import uuid
from django.core.validators import MinValueValidator
from django.utils import timezone

class Personne(models.Model):
    TYPE_PERSONNE = [
        ('FIDELE', 'Fidèle'),
        ('EMPLOYE', 'Employé'),
        ('CURE', 'Curé'),
        ('DONATEUR', 'Donateur'),
        ('BENEVOLE', 'Bénévole'),
        ('DETENTEUR', 'Détenteur de savoir'),
        ('ENTREPRISE', 'Entreprise'),
        ('AUTRE', 'Autre'),
    ]
    
    STATUS = [
        ('ACTIF', 'Actif'),
        ('INACTIF', 'Inactif'),
    ]
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    type_personne = models.CharField(max_length=20, choices=TYPE_PERSONNE)
    nom_complet = models.CharField(max_length=100, default="")
    adresse = models.TextField()
    date_naissance = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=100, blank=True, choices=STATUS)
    images = models.FileField(upload_to='personnes/images/', null=True, blank=True)

    class Meta:
        verbose_name = "Personne"
        verbose_name_plural = "Personnes"
        ordering = ['nom_complet']
    
    def __str__(self):
        return f"{self.nom_complet}"

class SavoirConnaissance(models.Model):
    TYPE_SAVOIR = [
        ('TRADITION', 'Tradition'),
        ('COMPETENCE', 'Compétence'),
        ('HISTOIRE', 'Histoire'),
        ('PRATIQUE', 'Pratique religieuse'),
        ('CHANT', 'Chant liturgique'),
        ('LITURGIE', 'Liturgie'),
        ('ARTISANAT', 'Artisanat religieux'),
        ('RECIT', 'Récit historique'),
        ('AUTRE', 'Autre'),
    ]
    
    identifiant = models.CharField(max_length=100, unique=True)
    titre = models.CharField(max_length=200)
    type_savoir = models.CharField(max_length=50, choices=TYPE_SAVOIR)
    description = models.TextField()
    detenteurs = models.ManyToManyField(Personne, related_name='savoirs_detenus', blank=True)
    document = models.FileField(upload_to='savoirsconnaissances/documents/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
 
    class Meta:
        verbose_name = "Savoir/Connaissance"
        verbose_name_plural = "Savoirs/Connaissances"
        ordering = ['-updated_at', 'titre']
    
    def __str__(self):
        return f"{self.titre} ({self.type_savoir})"


class Employe(models.Model):
    TYPE_CONTRAT = [
        ('CDI', 'CDI'),
        ('CDD', 'CDD'),
        ('STAGE', 'Stage'),
        ('BENEVOLE', 'Bénévolat'),
        ('TEMPS_PARTIEL', 'Temps partiel'),
    ]
    
    matricule = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    poste = models.CharField(max_length=100)
    salaire = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    date_embauche = models.DateField()
    date_fin = models.DateField()
    type_contrat = models.CharField(max_length=20, choices=TYPE_CONTRAT)
    competences = models.TextField(blank=True)
    personne = models.OneToOneField(Personne, on_delete=models.CASCADE, related_name='employe')

    
    class Meta:
        verbose_name = "Employé"
        verbose_name_plural = "Employés"
        ordering = ['matricule']

class Organisation(models.Model):
    TYPE_ORGANISATION = [
        ('ASSOCIATION', 'Association'),
        ('GROUPE', 'Groupe communautaire'),
        ('COMITE', 'Comité'),
        ('EQUIPE', 'Équipe de travail'),
        ('RESEAU', 'Réseau'),
        ('AUTRE', 'Autre'),
    ]
    
    identifiant = models.CharField(max_length=100, unique=True)
    contrat = models.TextField(blank=True)
    nom = models.CharField(max_length=200)
    adresse = models.TextField()
    date_debut = models.DateField()
    date_fin = models.DateField(null=True, blank=True)
    type_organisation = models.CharField(max_length=20, choices=TYPE_ORGANISATION, default='ASSOCIATION')
    description = models.TextField(blank=True)
    membres = models.ManyToManyField(Personne, through='MembreOrganisation', related_name='organisations')
    
    class Meta:
        verbose_name = "Organisation"
        verbose_name_plural = "Organisations"
        ordering = ['nom']
    
    def __str__(self):
        return f"{self.nom} ({self.identifiant})"


class MembreOrganisation(models.Model):
    ROLE_CHOICES = [
        ('PRESIDENT', 'Président'),
        ('SECRETAIRE', 'Secrétaire'),
        ('TRESORIER', 'Trésorier'),
        ('MEMBRE', 'Membre'),
        ('AUTRE', 'Autre'),
        ('COORDINATEUR', 'Coordinateur'),
    ]
    
    organisation = models.ForeignKey(Organisation, on_delete=models.CASCADE)
    personne = models.ForeignKey(Personne, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='MEMBRE')
    date_adhesion = models.DateField(default=timezone.now)
    date_fin_adhesion = models.DateField(null=True, blank=True)
    fonction = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Membre d'Organisation"
        verbose_name_plural = "Membres d'Organisation"
        unique_together = ['organisation', 'personne']


class Evenement(models.Model):
    TYPE_EVENEMENT = [
        ('CEREMONIE', 'Cérémonie religieuse'),
        ('FETE', 'Fête traditionnelle'),
        ('PELERINAGE', 'Pèlerinage'),
        ('FORMATION', 'Formation'),
        ('CONFERENCE', 'Conférence'),
        ('SPECTACLE', 'Spectacle'),
        ('EXPOSITION', 'Exposition'),
        ('REUNION', 'Réunion'),
        ('ATELIER', 'Atelier'),
        ('AUTRE', 'Autre'),
    ]
    
    identifiant = models.CharField(max_length=100, unique=True)
    nom = models.CharField(max_length=200)
    type_evenement = models.CharField(max_length=50, choices=TYPE_EVENEMENT)
    lieu = models.CharField(max_length=200)
    date = models.DateTimeField()
    description = models.TextField(blank=True)
    objectif = models.TextField(blank=True)
    nombre_participants_estime = models.IntegerField(validators=[MinValueValidator(0)], null=True, blank=True)
    organisateurs = models.ManyToManyField(Organisation, related_name='evenements_organises', blank=True)
    animateurs = models.ManyToManyField(Personne, related_name='evenements_animes', blank=True)
    medias = models.FileField(upload_to='evenements/medias/', null=True, blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Événement"
        verbose_name_plural = "Événements"
        ordering = ['-date']
    
