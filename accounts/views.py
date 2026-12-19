from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse
from django.contrib.auth.views import LoginView
from .forms import UserRegistrationForm

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'

    def get_success_url(self):
        if self.request.user.role in ['admin', 'employee']:
            return reverse('dashboard:dashboard')
        return self.get_redirect_url() or reverse('products:home')

    def form_valid(self, form):
        user = form.get_user()
        messages.success(self.request, f'¡Bienvenido, {user.get_full_name()}!')
        return super().form_valid(form)

def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '¡Cuenta creada exitosamente!')
            return redirect('products:home')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile_view(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)
        user.phone = request.POST.get('phone', user.phone)
        user.address = request.POST.get('address', user.address)
        user.save()
        messages.success(request, 'Perfil actualizado exitosamente')
        return redirect('accounts:profile')

    return render(request, 'accounts/profile.html')

@login_required
def profile_update_view(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)
        user.phone = request.POST.get('phone', user.phone)
        user.address = request.POST.get('address', user.address)
        user.save()
        messages.success(request, 'Perfil actualizado exitosamente')
        return redirect('accounts:profile')

    return redirect('accounts:profile')

@login_required
def change_password_view(request):
    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password1 = request.POST.get('new_password1')
        new_password2 = request.POST.get('new_password2')

        if not request.user.check_password(old_password):
            messages.error(request, 'La contraseña actual es incorrecta')
            return redirect('accounts:profile')

        if new_password1 != new_password2:
            messages.error(request, 'Las nuevas contraseñas no coinciden')
            return redirect('accounts:profile')

        if len(new_password1) < 8:
            messages.error(request, 'La nueva contraseña debe tener al menos 8 caracteres')
            return redirect('accounts:profile')

        request.user.set_password(new_password1)
        request.user.save()
        messages.success(request, 'Contraseña cambiada exitosamente')
        return redirect('accounts:profile')

    return redirect('accounts:profile')

def logout_view(request):
    logout(request)
    messages.info(request, 'Has cerrado sesión exitosamente')
    return redirect('products:home')
