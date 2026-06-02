=== Gestion des Congés - Django ===

INSTALLATION :
1. Installer Python 3.14
2. Installer PostgreSQL et créer la base : conges_db
3. Ouvrir le cmd et taper :
   cd Desktop\gestion_conges
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsystemroles
   python manage.py createsuperuser
   python manage.py runserver

CONNEXION ADMIN :
Email : admin@admin.com
Mot de passe : admin123

RÔLES DISPONIBLES :
- Employé : crée des demandes de congé
- RH : valide ou rejette les demandes
- Manager : visualise l'équipe