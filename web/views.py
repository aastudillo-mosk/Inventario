from django.shortcuts import render

def inicio(request):
    return render(request, "InicioSesion.html")

def Menu(request):
    return render(request, "MenuPrincipal.html")

def bajas(request):
    return render(request, "Bajas.html")

# BBOSCH
def MenuBbosch(request):
    return render(request, "BBOSCH/MenuBbosch.html")

def ActivosBbosch(request):
    return render(request, "BBOSCH/ActivosBbosch.html")

def BodegaBbosch(request):
    return render(request, "BBOSCH/BodegaBbosch.html")

def OtrosBbosch(request):
    return render(request, "BBOSCH/OtrosBbosch.html")

# FMT
def ActivosFMT(request):
    return render(request, "FMT/ActivosFMT.html")

def OtrosFMT(request):
    return render(request, "FMT/OtrosFMT.html")

def BodegaFMT(request):
    return render(request, "FMT/BodegaFMT.html")

def MenuFMT(request):
    return render(request, "FMT/MenuFMT.html")

# SDI
def ActivosSDI(request):
    return render(request, "SDI/ActivosSDI.html")

def OtrosSDI(request):
    return render(request, "SDI/OtrosSDI.html")

def BodegaSDI(request):
    return render(request, "SDI/BodegaSDI.html")

def MenuSDI(request):
    return render(request, "SDI/MenuSDI.html")

# BBGB
def ActivosBBGB(request):
    return render(request, "BBGB/ActivosBBGB.html")

def OtrosBBGB(request):
    return render(request, "BBGB/OtrosBBGB.html")

def BodegaBBGB(request):
    return render(request, "BBGB/BodegaBBGB.html")

def MenuBBGB(request):
    return render(request, "BBGB/MenuBBGB.html")

###############################PRUEBA########################################
from django.shortcuts import render, redirect
from functools import wraps

# Credenciales fijas
VALID_USER = 'admin'
VALID_PASS = 'admin'

def login_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if request.session.get('is_authenticated'):
            return view_func(request, *args, **kwargs)
        return redirect('InicioSesion')
    return _wrapped

def login_view(request):
    # Si ya está autenticado, redirige al menú
    if request.session.get('is_authenticated'):
        return redirect('MenuPrincipal')

    context = {'error': None}
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        if username == VALID_USER and password == VALID_PASS:
            request.session['is_authenticated'] = True
            request.session['username'] = username
            return redirect('MenuPrincipal')
        else:
            context['error'] = 'Usuario o contraseña incorrectos.'
    return render(request, 'InicioSesion.html', context)

@login_required
def home_view(request):
    username = request.session.get('username', 'usuario')
    return render(request, 'MenuPrincipal.html', {'username': username})

def logout_view(request):
    request.session.flush()
    return redirect('InicioSesion')