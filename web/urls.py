from django.urls import path
from . import views

urlpatterns = [
    #path('', views.inicio, name='InicioSesion'),

    path('', views.Menu, name='MenuPrincipal'),
    path('Bajas', views.bajas, name='Bajas'),

    # BBOSCH
    path('Menubbosch', views.MenuBbosch, name='MenuBbosch'),
    path('Activosbbosch', views.ActivosBbosch, name='ActivosBbosch'),
    path('Bodegabbosch', views.BodegaBbosch, name='BodegaBbosch'),
    path('Otrosbbosch', views.OtrosBbosch, name='OtrosBbosch'),

    #FMT
    path('MenuFMT', views.MenuFMT, name='MenuFMT'),
    path('ActivosFMT', views.ActivosFMT, name='ActivosFMT'),
    path('BodegaFMT', views.BodegaFMT, name='BodegaFMT'),
    path('OtrosFMT', views.OtrosFMT, name='OtrosFMT'),

    #SDI 
    path('MenuSDI', views.MenuSDI, name='MenuSDI'),
    path('ActivosSDI', views.ActivosSDI, name='ActivosSDI'),
    path('BodegaSDI', views.BodegaSDI, name='BodegaSDI'),
    path('OtrosSDI', views.OtrosSDI, name='OtrosSDI'),

    #BBGB
    path('MenuBBGB', views.MenuBBGB, name='MenuBBGB'),
    path('ActivosBBGB', views.ActivosBBGB, name='ActivosBBGB'),
    path('BodegaBBGB', views.BodegaBBGB, name='BodegaBBGB'),
    path('OtrosBBGB', views.OtrosBBGB, name='OtrosBBGB'),
]