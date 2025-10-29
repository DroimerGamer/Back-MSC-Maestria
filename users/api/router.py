from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users.api.views import *

urlpatterns = [
    path('auth/register', RegisterView.as_view(), name='user_create'),
    path('auth/login', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/me', UserView.as_view()),
    path('users/', UserListView.as_view(), name='user_list'),
    path('users/delete/<int:pk>/', UserDeleteAPIView.as_view(), name='user-delete'),
    path('users/edit/<int:pk>/', UserEditAPIView.as_view(), name='user-edit'),
    path('users/detail/<int:pk>/', UserDetailAPIView.as_view(), name='user-detail'),
    path('users/updatep/<int:pk>', UserPasswordUpdateAPIView.as_view(), name='user-update-password'),
    path('users/acperfil/<int:pk>/', UpdatePerfil.as_view(), name='update-perfil'),
]


