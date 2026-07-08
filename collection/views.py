from django.urls import reverse_lazy, reverse
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import redirect
from django.http import JsonResponse

from .models import Game
from .forms import GameForm, RegisterForm, ProfileForm


class GameListView(LoginRequiredMixin, ListView):

    model = Game
    template_name = "game_list.html"
    context_object_name = "games"

    def get_queryset(self):

        queryset = Game.objects.filter(owner=self.request.user)

        search = self.request.GET.get("search")
        status = self.request.GET.get("status")
        genre = self.request.GET.get("genre")
        rating = self.request.GET.get("rating")
        sort = self.request.GET.get("sort")

        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(developer__icontains=search)
            )

        if status:
            queryset = queryset.filter(status=status)

        if genre:
            queryset = queryset.filter(genre__icontains=genre)

        if rating:
            queryset = queryset.filter(rating__gte=rating)

        if sort == "name":
            queryset = queryset.order_by("name")

        elif sort == "-name":
            queryset = queryset.order_by("-name")

        elif sort == "year":
            queryset = queryset.order_by("release_year")

        elif sort == "-year":
            queryset = queryset.order_by("-release_year")

        elif sort == "rating":
            queryset = queryset.order_by("-rating")

        return queryset

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)
        games = self.get_queryset()

        context["total_games"] = games.count()
        context["playing_games"] = games.filter(status="playing").count()
        context["completed_games"] = games.filter(status="completed").count()
        context["planned_games"] = games.filter(status="planned").count()

        
        all_user_games = Game.objects.filter(owner=self.request.user)
        unique_genres = all_user_games.values_list('genre', flat=True).distinct()
        
        
        context["available_genres"] = sorted(list(set(g.strip() for g in unique_genres if g)))

        return context


class GameDetailView(LoginRequiredMixin, DetailView):

    model = Game
    template_name = "game_detail.html"
    context_object_name = "game"

    def get_queryset(self):
        return Game.objects.filter(owner=self.request.user)


class GameCreateView(LoginRequiredMixin, CreateView):

    model = Game
    form_class = GameForm
    template_name = "game_create.html"
    success_url = reverse_lazy("game_list")

    def form_valid(self, form):

        form.instance.owner = self.request.user

        return super().form_valid(form)


class GameUpdateView(LoginRequiredMixin, UpdateView):

    model = Game
    form_class = GameForm
    template_name = "game_edit.html"
    success_url = reverse_lazy("game_list")

    def get_queryset(self):
        return Game.objects.filter(owner=self.request.user)


class GameDeleteView(LoginRequiredMixin, DeleteView):

    model = Game
    template_name = "game_delete.html"
    success_url = reverse_lazy("game_list")

    def get_queryset(self):
        return Game.objects.filter(owner=self.request.user)


class RegisterView(CreateView):

    model = User
    form_class = RegisterForm
    template_name = "register.html"
    success_url = reverse_lazy("game_list")

    def form_valid(self, form):

        response = super().form_valid(form)

        login(self.request, self.object)

        return response


class UserProfileView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "profile.html"
    context_object_name = "profile_user"
    slug_field = "username"
    slug_url_kwarg = "username"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.get_object()
        user_games = user.games.all()
        
        context["total_games"] = user_games.count()
        context["playing_games"] = user_games.filter(status="playing").count()
        context["completed_games"] = user_games.filter(status="completed").count()
        context["planned_games"] = user_games.filter(status="planned").count()
        context["recent_activity"] = user_games.order_by("-id")[:3]
        
        if self.request.user == user:
            context["form"] = ProfileForm(instance=user.profile)
            
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        if request.user != self.object:
            return redirect('user_profile', username=self.object.username)
            
        form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            
        return redirect('user_profile', username=self.object.username)
    

def ajax_game_search(request):
    query = request.GET.get('term', '')
    if len(query) < 1:
        return JsonResponse([], safe=False)
        
    games = Game.objects.filter(owner=request.user, name__icontains=query)[:5]
    
    results = []
    for game in games:
        cover_url = game.cover.url if game.cover else None
        results.append({
            'name': game.name,
            'rating': game.rating,
            'cover_url': cover_url,
            'detail_url': reverse('game_detail', args=[game.pk])
        })
        
    return JsonResponse(results, safe=False)
