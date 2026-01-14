from django.urls import path
from .views import (
    RegisterView,
    LoginView,
    PostListCreateView,
    UserProfileView,
    get_logged_in_user,
    update_logged_in_user,
)

urlpatterns = [
    path('users/register/', RegisterView.as_view(), name="register"),
    path('users/login/', LoginView.as_view()),
    path('posts/', PostListCreateView.as_view()),

    # Profile endpoints
    path('users/me/', get_logged_in_user, name='get-logged-in-user'),         # GET: View your profile
    path('users/me/update/', update_logged_in_user, name='update-user'),      # PUT/PATCH: Update your profile

    path('users/<int:id>/', UserProfileView.as_view(), name="user-profile"),
]
