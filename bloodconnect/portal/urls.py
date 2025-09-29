from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_donor, name='register'),
    path('request/', views.request_blood, name='request'),
    path('donors/', views.donor_list, name='donor_list'),
    path('donor/<int:donor_id>/', views.donor_detail, name='donor_detail'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),



]
