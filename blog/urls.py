from django.urls import path
from .views import home, post_detail,  thanks, feedback, register, profile, familyam
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', home, name='home'),
    path('post/<str:slug>/', post_detail, name='post_detail'),
    path('thanks/', thanks, name='thanks'),
    path('feedback/', feedback, name='feedback'),
    path('register/', register, name='register'),
    path('profile/', profile, name='profile'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(template_name='logout.html'), name='logout'),
]