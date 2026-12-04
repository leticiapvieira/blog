# blog\urls.py

from django.urls import path
from . import views

urlpatterns = [
        # Rota para página inicial
    path('', views.home, name='home'),

        # Rota para a página de contatos
    path('contacts/', views.contacts, name='contacts'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),

        # Login do usuário
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),

         # Perfil do usuário logado
    path('profile/', views.profile, name='profile'),

        # Editar perfil do usuário logado
    path('profile/edit/', views.edit_profile, name='edit_profile'),
   
        # Troca da senha
    path(
        'profile/password/',
        views.PasswordChangeView.as_view(),
        name='password_change'
    ),

        # Página de pesquisa
    path('search/', views.search, name='search'),                      

        # Sobre o site, sobre o autor, política de privacidade
    path('intro/', views.intro, name='intro'),

]
