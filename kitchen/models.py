from django.db import models


class Categorie(models.Model):
    nom = models.CharField(max_length=100)
    icone = models.CharField(max_length=50, blank=True, help_text="Classe CSS ou emoji")
    ordre = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['ordre']

    def __str__(self):
        return self.nom


class Plat(models.Model):
    DISPONIBILITE_CHOICES = [
        ('disponible', 'Disponible'),
        ('rupture', 'En rupture'),
        ('saisonnier', 'Saisonnier'),
    ]

    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, related_name='plats')
    nom = models.CharField(max_length=200)
    description = models.TextField()
    prix = models.DecimalField(max_digits=8, decimal_places=0, help_text="Prix en FCFA")
    image = models.ImageField(upload_to='plats/', blank=True, null=True)
    est_specialite = models.BooleanField(default=False, verbose_name="Spécialité de la maison")
    est_vegetarien = models.BooleanField(default=False)
    disponibilite = models.CharField(max_length=20, choices=DISPONIBILITE_CHOICES, default='disponible')
    ordre = models.PositiveIntegerField(default=0)
    date_ajout = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Plat"
        verbose_name_plural = "Plats"
        ordering = ['ordre', 'nom']

    def __str__(self):
        return f"{self.nom} ({self.categorie})"


class Reservation(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('confirmee', 'Confirmée'),
        ('annulee', 'Annulée'),
    ]

    nom = models.CharField(max_length=150, verbose_name="Nom complet")
    telephone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    date = models.DateField(verbose_name="Date de réservation")
    heure = models.TimeField(verbose_name="Heure")
    nombre_personnes = models.PositiveSmallIntegerField(default=2)
    message = models.TextField(blank=True, verbose_name="Demandes spéciales")
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Réservation"
        verbose_name_plural = "Réservations"
        ordering = ['-date', '-heure']

    def __str__(self):
        return f"{self.nom} — {self.date} à {self.heure} ({self.nombre_personnes} pers.)"


class MessageContact(models.Model):
    nom = models.CharField(max_length=150)
    email = models.EmailField()
    sujet = models.CharField(max_length=200)
    message = models.TextField()
    lu = models.BooleanField(default=False)
    date_envoi = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Message de contact"
        verbose_name_plural = "Messages de contact"
        ordering = ['-date_envoi']

    def __str__(self):
        return f"{self.nom} — {self.sujet}"