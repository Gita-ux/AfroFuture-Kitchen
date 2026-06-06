from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import Categorie, Plat, Reservation
from .forms import ReservationForm, ContactForm


def home(request):
    specialites = Plat.objects.filter(est_specialite=True, disponibilite='disponible')[:6]
    categories = Categorie.objects.prefetch_related('plats').all()
    context = {
        'specialites': specialites,
        'categories': categories,
        'page': 'home',
    }
    return render(request, 'pages/home.html', context)


def menu(request):
    categories = Categorie.objects.prefetch_related('plats').all()
    categorie_active = request.GET.get('cat', None)
    
    plats = Plat.objects.filter(disponibilite='disponible').select_related('categorie')
    if categorie_active:
        plats = plats.filter(categorie__id=categorie_active)

    context = {
        'categories': categories,
        'plats': plats,
        'categorie_active': int(categorie_active) if categorie_active else None,
        'page': 'menu',
    }
    return render(request, 'pages/menu.html', context)


def reservation(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            resa = form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'message': f'Réservation confirmée pour {resa.nom} le {resa.date} à {resa.heure}.'
                })
            messages.success(request, f'Réservation enregistrée ! Nous vous confirmons par téléphone.')
            return redirect('reservation')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    else:
        form = ReservationForm()

    context = {
        'form': form,
        'page': 'reservation',
    }
    return render(request, 'pages/reservation.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Message envoyé avec succès !'})
            messages.success(request, 'Votre message a été envoyé. Nous vous répondrons sous 24h.')
            return redirect('contact')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    else:
        form = ContactForm()

    context = {
        'form': form,
        'page': 'contact',
    }
    return render(request, 'pages/contact.html', context)


def menu_api(request):
    """Endpoint JSON pour le filtrage AJAX du menu"""
    categorie_id = request.GET.get('cat')
    plats = Plat.objects.filter(disponibilite='disponible').select_related('categorie')
    if categorie_id:
        plats = plats.filter(categorie__id=categorie_id)

    data = [{
        'id': p.id,
        'nom': p.nom,
        'description': p.description,
        'prix': str(p.prix),
        'categorie': p.categorie.nom,
        'est_specialite': p.est_specialite,
        'est_vegetarien': p.est_vegetarien,
        'image': p.image.url if p.image else '',
    } for p in plats]

    return JsonResponse({'plats': data})