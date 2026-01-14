from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    # Inscription
    path('register/', views.register, name='register'),
    
    # Connexion
    path('login/', views.CustomLoginView.as_view(), name='login'),
    
    # Déconnexion
    path('logout/', views.custom_logout, name='logout'),
    
    # Profil
    path('profile/', views.profile, name='profile'),
    
    # Changement de mot de passe
    path('password-change/', views.CustomPasswordChangeView.as_view(), name='password_change'),
    
    # Réinitialisation de mot de passe (par email)
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(
             template_name='accounts/password_reset.html'
         ), 
         name='password_reset'),
    
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(
             template_name='accounts/password_reset_done.html'
         ), 
         name='password_reset_done'),
    
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(
             template_name='accounts/password_reset_confirm.html'
         ), 
         name='password_reset_confirm'),
    
    path('password-reset-complete/', 
         auth_views.PasswordResetCompleteView.as_view(
             template_name='accounts/password_reset_complete.html'
         ), 
         name='password_reset_complete'),
]