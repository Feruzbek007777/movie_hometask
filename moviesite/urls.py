from django.contrib import admin
from django.urls import path, include
from moviesite.views import (
    HomeView, about, GenreView, MovieDetailView,
    MovieCreateView, MovieUpdateView, MovieDeleteView,
    ProfileView, logout_view
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomeView.as_view(), name="main"),
    path("about/", about, name="about"),
    path("genre/<int:movie_id>/", GenreView.as_view(), name="by_genre"),
    path("movie/<int:movie_id>/", MovieDetailView.as_view(), name="by_movie"),
    path("movie/add/", MovieCreateView.as_view(), name="add_movie"),
    path("movie/<int:pk>/update/", MovieUpdateView.as_view(), name="update_movie"),
    path("movie/<int:pk>/delete/", MovieDeleteView.as_view(), name="delete_movie"),
    path("profile/<str:username>/", ProfileView.as_view(), name="profile"),
    path("logout/", logout_view, name="logout"),
    path("__debug__/", include("debug_toolbar.urls")),
]
