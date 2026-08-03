from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import RegisterView, LoginView, LogoutView, InstructorProfileView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('tokens/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', InstructorProfileView.as_view(), name='instructor-profile'),
]
