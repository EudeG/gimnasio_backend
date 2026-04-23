from django.urls import path
from .views import UsuarioListCreateView, UsuarioDetailView

urlpatterns = [
    path('',          UsuarioListCreateView.as_view(), name='lista-crear-usuario'),
    path('<int:ci>/', UsuarioDetailView.as_view(),     name='detalle-usuario'),
]