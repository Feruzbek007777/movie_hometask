from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.urls import reverse_lazy

from .models import Genre, Movie, Profile
from .forms import MovieForm


class HomeView(ListView):
    template_name = "moviesite/main.html"
    context_object_name = "movies"
    paginate_by = 3   # homega uladim mainga kirsez bilasiz ustoz !
    ordering = ['-created']
    extra_context = {
        "title": "Barcha filmlar",
    }

    def get_queryset(self):
        return Movie.objects.filter(published=True)

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context["genres"] = Genre.objects.all()
        return context


def about(request: HttpRequest):
    context = {
        "title": "About",
    }
    return render(request, "moviesite/about.html", context)


class GenreView(HomeView):
    def get_queryset(self):
        queryset = Movie.objects.filter(
            published=True,
            category_id=self.kwargs.get("movie_id")
        )
        return queryset


class MovieDetailView(DetailView):
    model = Movie
    pk_url_kwarg = "movie_id"
    extra_context = {
        "genres": Genre.objects.all(),
    }

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        movie = context.get("movie")
        context["title"] = movie.title
        return context


class MovieCreateView(PermissionRequiredMixin, CreateView):
    model = Movie
    form_class = MovieForm
    template_name = "moviesite/add_movie.html"
    permission_required = "movie.add_movie"

    def form_valid(self, form):
        movie = form.save(commit=False)
        movie.author = self.request.user
        movie.save()
        messages.success(self.request, "Film muvaffaqiyatli qo'shildi!")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Film qo'shish"
        return context


class MovieUpdateView(PermissionRequiredMixin, UpdateView):
    model = Movie
    form_class = MovieForm
    template_name = "moviesite/add_movie.html"
    permission_required = "movie.change_movie"

    def form_valid(self, form):
        messages.success(self.request, "Film muvaffaqiyatli yangilandi!")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Filmni yangilash"
        return context


class MovieDeleteView(PermissionRequiredMixin, DeleteView):
    model = Movie
    template_name = "moviesite/delete_movie.html"
    success_url = reverse_lazy("main")
    permission_required = "movie.delete_movie"

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Film muvaffaqiyatli o'chirildi!")
        return super().delete(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Filmni o'chirish"
        return context


class ProfileView(View):
    def get(self, request, username: str):
        user = get_object_or_404(User, username=username)
        context = {
            "user": user,
            "title": str(user.username).title() + " profili"
        }
        try:
            profile = Profile.objects.get(user=user)
            context["profile"] = profile
        except:
            pass
        return render(request, "profile.html", context)


@login_required
def logout_view(request: HttpRequest):
    from django.contrib.auth import logout
    logout(request)
    return redirect("main")
