from django.contrib import admin
from .models import Service, Employe, DemandeConge


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['nom', 'description']
    search_fields = ['nom']


@admin.register(Employe)
class EmployeAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'poste', 'service', 'date_embauche', 'solde_conges']
    list_filter = ['service']
    search_fields = ['utilisateur_nom', 'utilisateur_prenom']


@admin.register(DemandeConge)
class DemandeCongeAdmin(admin.ModelAdmin):
    list_display = ['employe', 'type_conge', 'date_debut', 'date_fin', 'statut', 'date_demande']
    list_filter = ['statut', 'type_conge']
    search_fields = ['employe_utilisateur_nom']