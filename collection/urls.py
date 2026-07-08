from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView



urlpatterns = [
    path('', views.GameListView.as_view(), name='game_list'),

    path('game/<int:pk>/', views.GameDetailView.as_view(), name='game_detail'),

    path('create/', views.GameCreateView.as_view(), name='game_create'),

    path('edit/<int:pk>/', views.GameUpdateView.as_view(), name='game_edit'),

    path('delete/<int:pk>/', views.GameDeleteView.as_view(), name='game_delete'),

    path('register/', views.RegisterView.as_view(), name='register'),

    path('login/', LoginView.as_view(template_name='login.html'), name='login'),

    path('logout/', LogoutView.as_view(), name='logout'),

    path('profile/<str:username>/', views.UserProfileView.as_view(), name='user_profile'),

    path('ajax-search/', views.ajax_game_search, name='ajax_game_search'),


]


