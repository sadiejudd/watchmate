from django.urls import path
# from .views import movie_list, movie_detail
from watchlist_app.api.views import MovieListAV, MovieDetailAV

urlpatterns = [
    path('list/', MovieListAV.as_view(), name = 'movie_list'),
    path('list/<int:pk>/', MovieDetailAV.as_view(), name = 'movie_detail'),

]