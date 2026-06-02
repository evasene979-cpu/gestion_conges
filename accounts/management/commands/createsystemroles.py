from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from conges.models import DemandeConge, Employe, Service


class Command(BaseCommand):
    help = 'Crée les rôles système de base'

    def handle(self, *args, **kwargs):
        # Créer le groupe Employé
        employe_group, created = Group.objects.get_or_create(name='Employé')
        if created:
            self.stdout.write(self.style.SUCCESS('Groupe Employé créé'))

        # Créer le groupe RH
        rh_group, created = Group.objects.get_or_create(name='RH')
        if created:
            self.stdout.write(self.style.SUCCESS('Groupe RH créé'))

        # Créer le groupe Manager
        manager_group, created = Group.objects.get_or_create(name='Manager')
        if created:
            self.stdout.write(self.style.SUCCESS('Groupe Manager créé'))

        # Permissions pour DemandeConge
        ct_demande = ContentType.objects.get_for_model(DemandeConge)
        ct_employe = ContentType.objects.get_for_model(Employe)
        ct_service = ContentType.objects.get_for_model(Service)

        # Permissions Employé
        perm_add_demande = Permission.objects.get(codename='add_demandeconge', content_type=ct_demande)
        perm_view_demande = Permission.objects.get(codename='view_demandeconge', content_type=ct_demande)
        employe_group.permissions.set([perm_add_demande, perm_view_demande])

        # Permissions RH
        perm_change_demande = Permission.objects.get(codename='change_demandeconge', content_type=ct_demande)
        perm_delete_demande = Permission.objects.get(codename='delete_demandeconge', content_type=ct_demande)
        perm_view_employe = Permission.objects.get(codename='view_employe', content_type=ct_employe)
        rh_group.permissions.set([
            perm_add_demande, perm_view_demande,
            perm_change_demande, perm_delete_demande,
            perm_view_employe
        ])

        # Permissions Manager
        perm_view_service = Permission.objects.get(codename='view_service', content_type=ct_service)
        manager_group.permissions.set([
            perm_view_demande,
            perm_view_employe,
            perm_view_service
        ])

        self.stdout.write(self.style.SUCCESS('Tous les rôles ont été créés avec succès !'))