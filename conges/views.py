from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import DemandeConge, Employe, Service
from .forms import DemandeCongeForm


@login_required
def nouvelle_demande(request):
    try:
        employe = request.user.employe
    except Employe.DoesNotExist:
        messages.error(request, "Vous n'avez pas de fiche employé.")
        return redirect('dashboard')

    if request.method == 'POST':
        form = DemandeCongeForm(request.POST)
        if form.is_valid():
            demande = form.save(commit=False)
            demande.employe = employe
            demande.save()
            messages.success(request, 'Demande envoyée avec succès !')
            return redirect('mes_demandes')
    else:
        form = DemandeCongeForm()
    return render(request, 'conges/nouvelle_demande.html', {'form': form})


class MesDemandesView(LoginRequiredMixin, ListView):
    model = DemandeConge
    template_name = 'conges/mes_demandes.html'
    context_object_name = 'demandes'
    paginate_by = 10

    def get_queryset(self):
        try:
            return DemandeConge.objects.filter(employe=self.request.user.employe)
        except Employe.DoesNotExist:
            return DemandeConge.objects.none()


class DetailDemandeView(LoginRequiredMixin, DetailView):
    model = DemandeConge
    template_name = 'conges/detail_demande.html'
    context_object_name = 'demande'


class ToutesDemandesView(LoginRequiredMixin, ListView):
    model = DemandeConge
    template_name = 'conges/toutes_demandes.html'
    context_object_name = 'demandes'
    paginate_by = 10

    def get_queryset(self):
        return DemandeConge.objects.all()


@login_required
def valider_demande(request, pk):
    demande = get_object_or_404(DemandeConge, pk=pk)
    demande.statut = 'approuve'
    demande.traite_par = request.user
    demande.save()
    employe = demande.employe
    employe.solde_conges -= demande.nombre_jours()
    employe.save()
    messages.success(request, 'Demande approuvée !')
    return redirect('toutes_demandes')


@login_required
def rejeter_demande(request, pk):
    demande = get_object_or_404(DemandeConge, pk=pk)
    demande.statut = 'rejete'
    demande.traite_par = request.user
    if request.method == 'POST':
        demande.commentaire_rh = request.POST.get('commentaire', '')
    demande.save()
    messages.warning(request, 'Demande rejetée.')
    return redirect('toutes_demandes')


class EquipeView(LoginRequiredMixin, ListView):
    model = Employe
    template_name = 'conges/equipe.html'
    context_object_name = 'employes'

    def get_queryset(self):
        try:
            service = request.user.employe.service
            return Employe.objects.filter(service=service)
        except:
            return Employe.objects.all()


class ListeEmployesView(LoginRequiredMixin, ListView):
    model = Employe
    template_name = 'conges/liste_employes.html'
    context_object_name = 'employes'
    paginate_by = 10