from django.db import models
from accounts.models import CustomUser


class Service(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def _str_(self):
        return self.nom

    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"


class Employe(models.Model):
    utilisateur = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='employe')
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True, related_name='employes')
    poste = models.CharField(max_length=100)
    date_embauche = models.DateField()
    solde_conges = models.IntegerField(default=30)

    def _str_(self):
        return f"{self.utilisateur.get_full_name()} - {self.poste}"

    class Meta:
        verbose_name = "Employé"
        verbose_name_plural = "Employés"


class DemandeConge(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('approuve', 'Approuvé'),
        ('rejete', 'Rejeté'),
    ]
    TYPE_CHOICES = [
        ('annuel', 'Congé annuel'),
        ('maladie', 'Congé maladie'),
        ('maternite', 'Congé maternité'),
        ('sans_solde', 'Congé sans solde'),
    ]

    employe = models.ForeignKey(Employe, on_delete=models.CASCADE, related_name='demandes')
    type_conge = models.CharField(max_length=20, choices=TYPE_CHOICES, default='annuel')
    date_debut = models.DateField()
    date_fin = models.DateField()
    motif = models.TextField(blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    date_demande = models.DateTimeField(auto_now_add=True)
    traite_par = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='demandes_traitees')
    commentaire_rh = models.TextField(blank=True)

    def nombre_jours(self):
        delta = self.date_fin - self.date_debut
        return delta.days + 1

    def _str_(self):
        return f"{self.employe} - {self.date_debut} au {self.date_fin}"

    class Meta:
        verbose_name = "Demande de congé"
        verbose_name_plural = "Demandes de congé"
        ordering = ['-date_demande']