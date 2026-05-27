from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import (
    AlbumListCreateView,
    AlbumDetailView,
    PhotoListCreateView,
    PhotoDetailView,
    StoryListCreateView,
    StoryDetailView,
    UserRegisterView,
)

urlpatterns = [
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/register/", UserRegisterView.as_view(), name="user-register"),
    path("api/albums/", AlbumListCreateView.as_view(), name="album-list"),
    path("api/albums/<int:pk>/", AlbumDetailView.as_view(), name="album-detail"),
    path("api/photos/", PhotoListCreateView.as_view(), name="photo-list"),
    path("api/photos/<int:pk>/", PhotoDetailView.as_view(), name="photo-detail"),
    path("api/stories/", StoryListCreateView.as_view(), name="story-list"),
    path("api/stories/<int:pk>/", StoryDetailView.as_view(), name="story-detail"),
]
