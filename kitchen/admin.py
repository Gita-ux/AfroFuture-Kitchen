from django.contrib import admin
from .models import Categorie, Plat, Reservation, MessageContact


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'ordre']
    ordering = ['ordre']


@admin.register(Plat)
class PlatAdmin(admin.ModelAdmin):
    list_display = ['nom', 'categorie', 'prix', 'disponibilite', 'est_specialite']
    list_filter = ['categorie', 'disponibilite', 'est_specialite', 'est_vegetarien']
    list_editable = ['prix', 'disponibilite', 'est_specialite']
    search_fields = ['nom', 'description']
    ordering = ['categorie', 'ordre']


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['nom', 'date', 'heure', 'nombre_personnes', 'telephone', 'statut']
    list_filter = ['statut', 'date']
    list_editable = ['statut']
    search_fields = ['nom', 'telephone', 'email']
    ordering = ['-date', '-heure']


@admin.register(MessageContact)
class MessageContactAdmin(admin.ModelAdmin):
    list_display = ['nom', 'email', 'sujet', 'lu', 'date_envoi']
    list_filter = ['lu']
    list_editable = ['lu']
    search_fields = ['nom', 'email', 'sujet']