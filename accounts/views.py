from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import (
    LoginView, LogoutView, PasswordChangeView, PasswordResetView
)
from django.urls import reverse_lazy
from .forms import RegisterForm, LoginForm, UserUpdateForm


# === INSCRIPTION (REGISTER) ===
def register(request):
    """
    Vue pour l'inscription d'un nouvel utilisateur
    """
    if request.user.is_authenticated:
        # Si déjà connecté, rediriger vers l'accueil
        return redirect('home')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Connecter automatiquement après inscription
            login(request, user)
            messages.success(
                request, 
                f'Bienvenue {user.username} ! Votre compte a été créé avec succès.'
            )
            return redirect('home')
    else:
        form = RegisterForm()
    
    return render(request, 'accounts/register.html', {'form': form})


# === CONNEXION (LOGIN) - Class-Based View ===
class CustomLoginView(LoginView):
    """
    Vue de connexion personnalisée
    """
    form_class = LoginForm
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True  # Rediriger si déjà connecté
    
    def get_success_url(self):
        return reverse_lazy('home')
    
    def form_valid(self, form):
        messages.success(
            self.request, 
            f'Bienvenue {form.get_user().username} !'
        )
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(
            self.request,
            'Nom d\'utilisateur ou mot de passe incorrect.'
        )
        return super().form_invalid(form)


# === DÉCONNEXION (LOGOUT) ===
@login_required
def custom_logout(request):
    """
    Vue pour déconnecter l'utilisateur
    """
    logout(request)
    messages.info(request, 'Vous avez été déconnecté.')
    return redirect('login')


# === PROFIL UTILISATEUR ===
@login_required
def profile(request):
    """
    Vue du profil utilisateur
    """
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Votre profil a été mis à jour avec succès !')
            return redirect('profile')
    else:
        form = UserUpdateForm(instance=request.user)
    
    context = {
        'form': form,
        'user': request.user
    }
    return render(request, 'accounts/profile.html', context)


# === CHANGEMENT DE MOT DE PASSE ===
class CustomPasswordChangeView(PasswordChangeView):
    """
    Vue pour changer le mot de passe
    """
    template_name = 'accounts/password_change.html'
    success_url = reverse_lazy('profile')
    
    def form_valid(self, form):
        messages.success(
            self.request,
            'Votre mot de passe a été changé avec succès !'
        )
        return super().form_valid(form)