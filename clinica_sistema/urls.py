from django.contrib import admin
from django.urls import path
from agendamentos.views import gerenciar_consultas

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', gerenciar_consultas, name='gerenciar_consultas'),
]
