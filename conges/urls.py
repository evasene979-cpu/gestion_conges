from django.urls import path
from . import views

urlpatterns = [
    path('', views.MesDemandesView.as_view(), name='mes_demandes'),
    path('nouvelle-demande/', views.nouvelle_demande, name='nouvelle_demande'),
    path('demande/<int:pk>/', views.DetailDemandeView.as_view(), name='detail_demande'),
    path('toutes-demandes/', views.ToutesDemandesView.as_view(), name='toutes_demandes'),
    path('valider/<int:pk>/', views.valider_demande, name='valider_demande'),
    path('rejeter/<int:pk>/', views.rejeter_demande, name='rejeter_demande'),
    path('equipe/', views.EquipeView.as_view(), name='equipe'),
    path('employes/', views.ListeEmployesView.as_view(), name='liste_employes'),
]