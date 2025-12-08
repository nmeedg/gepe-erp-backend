from django.db import models
from immaterial.models import Personne


# Create your models here.
class PatrimoineMaterial(models.Model):
    """Classe de base pour tous les patrimoines matériels"""
    TYPE_PATRIMOINE = [
        ('MOBILIER', 'Bien mobilier'),
        ('IMMOBILIER', 'Bien immobilier'),
        ('DOCUMENT', 'Document'),
        ('OEUVRE_ART', 'Œuvre d art'),
    ]
    
    ETAT_CONSERVATION = [
        ('EXCELLENT', 'Excellent'),
        ('BON', 'Bon'),
        ('MOYEN', 'Moyen'),
        ('MAUVAIS', 'Mauvais'),
        ('TRES_MAUVAIS', 'Très mauvais'),
        ('RESTAURATION', 'Nécessite restauration'),
    ]
    
    reference = models.CharField(max_length=100, unique=True)
    nom = models.CharField(max_length=200)
    type_patrimoine = models.CharField(max_length=20, choices=TYPE_PATRIMOINE)
    date_acquisition = models.DateField()
    localisation = models.CharField(max_length=200)
    etat = models.CharField(max_length=20, choices=ETAT_CONSERVATION, default='BON')
    description = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    documents = models.FileField(upload_to='patrimoine_material/documents/', null=True, blank=True)
    
    class Meta:
        ordering = ['nom']
    
    def __str__(self):
        return f"{self.nom} ({self.reference})"

class BienMobilier(PatrimoineMaterial):
    TYPE_MOBILIER = [
        ('MOBILIER_LITURGIQUE', 'Mobilier liturgique'),
        ('OBJET_CULTE', 'Objet de culte'),
        ('VETEMENT_LITURGIQUE', 'Vêtement liturgique'),
        ('INSTRUMENT_MUSIQUE', 'Instrument de musique'),
        ('DECORATION', 'Décoration'),
        ('MOBILIER_CLASSE', 'Mobilier classé'),
        ('AUTRE', 'Autre'),
    ]
    
    MATERIAUX = [
        ('BOIS', 'Bois'),
        ('METAL', 'Métal'),
        ('PIERRE', 'Pierre'),
        ('TEXTILE', 'Textile'),
        ('CERAMIQUE', 'Céramique'),
        ('VERRE', 'Verre'),
        ('OR', 'Or'),
        ('ARGENT', 'Argent'),
        ('BRONZE', 'Bronze'),
        ('IVOIRE', 'Ivoire'),
        ('AUTRE', 'Autre'),
    ]
    
    code = models.CharField(max_length=50, unique=True)
    type_mobilier = models.CharField(max_length=30, choices=TYPE_MOBILIER)
    materiau = models.CharField(max_length=20, choices=MATERIAUX)
    valeur_assuree = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    poids = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, help_text="Poids en kg")
    dimensions = models.CharField(max_length=100, blank=True, help_text="Longueur x Largeur x Hauteur (cm)")
    est_classé = models.BooleanField(default=False)
    date_classement = models.DateField(null=True, blank=True)
    
    class Meta:
        verbose_name = "Bien Mobilier"
        verbose_name_plural = "Biens Mobiliers"
        ordering = ['type_mobilier', 'nom']
    
    def save(self, *args, **kwargs):
        self.type_patrimoine = 'MOBILIER'
        super().save(*args, **kwargs)

class Document(PatrimoineMaterial):
    TYPE_DOCUMENT = [
        ('ARCHIVE_HISTORIQUE', 'Archive historique'),
        ('MANUSCRIT', 'Manuscrit'),
        ('LIVRE_LITURGIQUE', 'Livre liturgique'),
        ('PHOTOGRAPHIE', 'Photographie'),
        ('PLAN_ARCHITECTURAL', 'Plan architectural'),
        ('DOCUMENT_LEGAL', 'Document légal'),
        ('CORRESPONDANCE', 'Correspondance'),
        ('AUTRE', 'Autre'),
    ]
    
    SUPPORT = [
        ('PAPIER', 'Papier'),
        ('PARCHEMIN', 'Parchemin'),
        ('NUMERIQUE', 'Numérique'),
        ('PHOTO', 'Photographie'),
        ('MICROFILM', 'Microfilm'),
        ('AUTRE', 'Autre'),
    ]
    
    type_document = models.CharField(max_length=30, choices=TYPE_DOCUMENT)
    support = models.CharField(max_length=20, choices=SUPPORT)
    lieu_conservation = models.CharField(max_length=200)
    auteur = models.CharField(max_length=200, blank=True)
    langue = models.CharField(max_length=50, default='Français')
    nombre_pages = models.IntegerField(null=True, blank=True)
    fichier_numérique = models.FileField(upload_to='documents/', null=True, blank=True)
    est_numérisé = models.BooleanField(default=False)
    date_numérisation = models.DateField(null=True, blank=True)
    
    class Meta:
        verbose_name = "Document"
        verbose_name_plural = "Documents"
        ordering = ['type_document', 'nom']
    
    def save(self, *args, **kwargs):
        self.type_patrimoine = 'DOCUMENT'
        super().save(*args, **kwargs)

class BienImmobilier(PatrimoineMaterial):
    TYPE_IMMOBILIER = [
        ('EGLISE', 'Église'),
        ('CHAPELLE', 'Chapelle'),
        ('PRESBYTERE', 'Presbytère'),
        ('SALLE_PAROISSIALE', 'Salle paroissiale'),
        ('CIMETIERE', 'Cimetière'),
        ('BATIMENT_ADMINISTRATIF', 'Bâtiment administratif'),
        ('LOGEMENT_SERVICE', 'Logement de service'),
        ('TERRAIN', 'Terrain'),
        ('AUTRE', 'Autre'),
    ]
    
    STATUT_JURIDIQUE = [
        ('PROPRIETE_EGLISE', 'Propriété de l église'),
        ('DOMANIAL', 'Domanial'),
        ('LOCATION', 'En location'),
        # ('USUFRUIT', 'Usufruit'),
        ('AUTRE', 'Autre'),
    ]
    
    type_immobilier = models.CharField(max_length=30, choices=TYPE_IMMOBILIER)
    adresse = models.TextField()
    valeur_estimee = models.DecimalField(max_digits=15, decimal_places=2)
    capacite = models.IntegerField(help_text="Capacité d'accueil en personnes", null=True, blank=True)
    superficie = models.DecimalField(max_digits=10, decimal_places=2, help_text="Superficie en m²")
    location = models.BooleanField(default=False)
    statut_juridique = models.CharField(max_length=30, choices=STATUT_JURIDIQUE, default='PROPRIETE_EGLISE')
    annee_construction = models.IntegerField(null=True, blank=True)
    style_architectural = models.CharField(max_length=100, blank=True)
    nombre_etages = models.IntegerField(default=1)
    surface_terrain = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text="Surface du terrain en m²")
    equipements = models.TextField(blank=True, help_text="Équipements disponibles")
    extra = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Bien Immobilier"
        verbose_name_plural = "Biens Immobiliers"
        ordering = ['type_immobilier', 'nom']
    
    def save(self, *args, **kwargs):
        self.type_patrimoine = 'IMMOBILIER'
        super().save(*args, **kwargs)

class OeuvreArt(PatrimoineMaterial):
    TYPE_OEUVRE = [
        ('TABLEAU', 'Tableau'),
        ('SCULPTURE', 'Sculpture'),
        ('VITRAIL', 'Vitrail'),
        ('FRESQUE', 'Fresque'),
        ('STATUE', 'Statue'),
        ('OBJET_ART', 'Objet d art'),
        ('MOBILIER_ART', 'Mobilier d art'),
        ('TAPISSERIE', 'Tapisserie'),
        ('AUTRE', 'Autre'),
    ]
    
    type_oeuvre = models.CharField(max_length=20, choices=TYPE_OEUVRE)
    auteur = models.CharField(max_length=200)
    dimensions_oeuvre = models.CharField(max_length=100, blank=True, help_text="Longueur x Largeur x Hauteur (cm)")
    valeur_assuree = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    lieu_creation = models.CharField(max_length=100, blank=True)
    provenance = models.TextField(blank=True, help_text="Historique de provenance")
    exposée = models.BooleanField(default=True)
    conditions_conservation = models.TextField(blank=True, help_text="Conditions spécifiques de conservation")
    
    class Meta:
        verbose_name = "Œuvre d Art"
        verbose_name_plural = "Œuvres d Art"
        ordering = ['type_oeuvre', 'auteur', 'nom']
    
    def save(self, *args, **kwargs):
        self.type_patrimoine = 'OEUVRE_ART'
        super().save(*args, **kwargs)


class PhotoPatrimoine(models.Model):
    """Gestion des photos associées au patrimoine"""
    patrimoine = models.ForeignKey(PatrimoineMaterial, on_delete=models.CASCADE, related_name='photos')
    titre = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='patrimoine/photos/')
    date_prise_vue = models.DateField(null=True, blank=True)
    auteur_photo = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    est_principale = models.BooleanField(default=False)
    date_ajout = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-est_principale', '-date_prise_vue']
        verbose_name = "Photo de Patrimoine"
        verbose_name_plural = "Photos de Patrimoine"
    
    def __str__(self):
        return f"Photo {self.titre} - {self.patrimoine.nom}"

class Assurance(models.Model):
    """Gestion des assurances des biens patrimoniaux"""
    TYPE_COUVERTURE = [
        ('TOUS_RISQUES', 'Tous risques'),
        ('INCENDIE', 'Incendie'),
        ('VOL', 'Vol'),
        ('DEGATS_EAU', 'Dégâts des eaux'),
        ('VANDALISME', 'Vandalisme'),
        ('AUTRE', 'Autre'),
    ]
    
    patrimoine = models.ForeignKey(PatrimoineMaterial, on_delete=models.CASCADE, related_name='assurances')
    compagnie = models.CharField(max_length=100)
    numero_contrat = models.CharField(max_length=100)
    type_couverture = models.CharField(max_length=20, choices=TYPE_COUVERTURE)
    date_debut = models.DateField()
    date_fin = models.DateField()
    montant_couverture = models.DecimalField(max_digits=12, decimal_places=2)
    prime_annuelle = models.DecimalField(max_digits=8, decimal_places=2)
    franchise = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    conditions = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-date_debut']
        verbose_name = "Assurance"
        verbose_name_plural = "Assurances"
    
    def __str__(self):
        return f"Assurance {self.compagnie}"

class EvenementMateriel(models.Model):
    """Table pour tracer tous les événements liés aux biens matériels"""
    TYPE_EVENEMENT = [
        ('EMPRUNT', 'Emprunt'),
        ('PRET', 'Prêt'),
        ('EXPOSITION', 'Exposition'),
        ('TRANSPORT', 'Transport/Voyage'),
        ('UTILISATION', 'Utilisation'),
        ('RESTAURATION', 'Restauration'),
        ('INSPECTION', 'Inspection'),
        ('INVENTAIRE', 'Inventaire'),
        ('PHOTOGRAPHIE', 'Séance photo'),
        ('NETTOYAGE', 'Nettoyage'),
        ('DEMENAGEMENT', 'Déménagement'),
        ('MESSE', 'Messe/Cérémonie'),
        ('CELEBRATION', 'Célébration spéciale'),
        ('VISITE', 'Visite guidée'),
        ('AUTRE', 'Autre événement'),
    ]
    
    STATUT_EVENEMENT = [
        ('PLANIFIE', 'Planifié'),
        ('EN_COURS', 'En cours'),
        ('TERMINE', 'Terminé'),
        ('ANNULE', 'Annulé'),
        ('REPORTE', 'Reporté'),
    ]
    
    reference = models.CharField(max_length=100, unique=True)
    type_evenement = models.CharField(max_length=20, choices=TYPE_EVENEMENT)
    nom = models.CharField(max_length=200)
    description = models.TextField()
    date_debut = models.DateTimeField()
    date_fin = models.DateTimeField(null=True, blank=True)
    lieu = models.CharField(max_length=200)
    statut = models.CharField(max_length=20, choices=STATUT_EVENEMENT, default='PLANIFIE')
    
    biens_mobiliers = models.ManyToManyField(BienMobilier, through='ParticipationBienMobilier', blank=True, related_name='evenements')
    documents = models.ManyToManyField(Document, through='ParticipationDocument', blank=True, related_name='evenements')
    oeuvres_art = models.ManyToManyField(OeuvreArt, through='ParticipationOeuvreArt', blank=True, related_name='evenements')
    biens_immobiliers = models.ManyToManyField(BienImmobilier, blank=True, related_name='evenements')
    
    responsable = models.ForeignKey(Personne, on_delete=models.SET_NULL, null=True, blank=True, related_name='evenements_responsable')
    participants = models.ManyToManyField(Personne, through='ParticipationPersonne', blank=True, related_name='evenements_participation')
    
    cout_estime = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    impact_patrimoine = models.TextField(blank=True, help_text="Impact sur l'état des biens")
    precautions = models.TextField(blank=True, help_text="Précautions prises")
    documents_joints = models.FileField(upload_to='evenements/documents/', null=True, blank=True)
    
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Événement Matériel"
        verbose_name_plural = "Événements Matériels"
        ordering = ['-date_debut']
    
    
    @property
    def duree(self):
        if self.date_fin:
            return self.date_fin - self.date_debut
        return None


class ParticipationBienMobilier(models.Model):
    """Table de liaison pour les biens mobiliers participant à un événement"""
    evenement = models.ForeignKey(EvenementMateriel, on_delete=models.CASCADE)
    bien_mobilier = models.ForeignKey(BienMobilier, on_delete=models.CASCADE)
    role = models.CharField(max_length=100, blank=True, help_text="Rôle du bien dans l'événement")
    etat_avant = models.CharField(max_length=20, choices=PatrimoineMaterial.ETAT_CONSERVATION)
    etat_apres = models.CharField(max_length=20, choices=PatrimoineMaterial.ETAT_CONSERVATION, null=True, blank=True)
    observations = models.TextField(blank=True)
    precautions_specifiques = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['evenement', 'bien_mobilier']
        verbose_name = "Participation de Bien Mobilier"
        verbose_name_plural = "Participations de Biens Mobiliers"
    
    def __str__(self):
        return f"{self.bien_mobilier.nom} - {self.evenement.nom}"

class ParticipationDocument(models.Model):
    """Table de liaison pour les documents participant à un événement"""
    evenement = models.ForeignKey(EvenementMateriel, on_delete=models.CASCADE)
    document = models.ForeignKey(Document, on_delete=models.CASCADE)
    role = models.CharField(max_length=100, blank=True, help_text="Rôle du document dans l'événement")
    etat_avant = models.CharField(max_length=20, choices=PatrimoineMaterial.ETAT_CONSERVATION)
    etat_apres = models.CharField(max_length=20, choices=PatrimoineMaterial.ETAT_CONSERVATION, null=True, blank=True)
    observations = models.TextField(blank=True)
    conditions_consultation = models.TextField(blank=True, help_text="Conditions de consultation pendant l'événement")
    
    class Meta:
        unique_together = ['evenement', 'document']
        verbose_name = "Participation de Document"
        verbose_name_plural = "Participations de Documents"
    
    def __str__(self):
        return f"{self.document.nom} - {self.evenement.nom}"

class ParticipationOeuvreArt(models.Model):
    """Table de liaison pour les œuvres d'art participant à un événement"""
    evenement = models.ForeignKey(EvenementMateriel, on_delete=models.CASCADE)
    oeuvre_art = models.ForeignKey(OeuvreArt, on_delete=models.CASCADE)
    role = models.CharField(max_length=100, blank=True, help_text="Rôle de l'œuvre dans l'événement")
    etat_avant = models.CharField(max_length=20, choices=PatrimoineMaterial.ETAT_CONSERVATION)
    etat_apres = models.CharField(max_length=20, choices=PatrimoineMaterial.ETAT_CONSERVATION, null=True, blank=True)
    observations = models.TextField(blank=True)
    conditions_exposition = models.TextField(blank=True, help_text="Conditions d'exposition pendant l'événement")
    
    class Meta:
        unique_together = ['evenement', 'oeuvre_art']
        verbose_name = "Participation d'Œuvre d'Art"
        verbose_name_plural = "Participations d'Œuvres d'Art"


class ParticipationPersonne(models.Model):
    """Table de liaison pour les personnes participant à un événement"""
    ROLE_CHOICES = [
        ('ORGANISATEUR', 'Organisateur'),
        ('RESPONSABLE', 'Responsable'),
        ('TRANSPORTEUR', 'Transporteur'),
        ('RESTAURATEUR', 'Restaurateur'),
        ('SECURITE', 'Agent de sécurité'),
        ('PHOTOGRAPHE', 'Photographe'),
        ('PRETEUR', 'Prêteur'),
        ('EMPRUNTEUR', 'Emprunteur'),
        ('VISITEUR', 'Visiteur'),
        ('AUTRE', 'Autre'),
    ]
    
    evenement = models.ForeignKey(EvenementMateriel, on_delete=models.CASCADE)
    personne = models.ForeignKey(Personne, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='VISITEUR')
    date_inscription = models.DateTimeField(auto_now_add=True)
    presence_confirmee = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['evenement', 'personne']
        verbose_name = "Participation de Personne"
        verbose_name_plural = "Participations de Personnes"