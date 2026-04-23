from django.urls import path
from .views import ListaRolesView, GestionRolUsuarioView, CambiarEstadoRolView

urlpatterns = [
    path('',                        ListaRolesView.as_view(),        name='lista-roles'),
    path('usuario/<int:ci>/',       GestionRolUsuarioView.as_view(), name='roles-usuario'),
    path('perfil/<int:perfil_id>/', CambiarEstadoRolView.as_view(),  name='cambiar-estado-rol'),
]