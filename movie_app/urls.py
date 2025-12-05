from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (UserProfileViewSet, CountryViewSet, DirectorListAPIView, DirectorDetailAPIView,
                    ActorListAPIView,ActorDetailAPIView, CountryListView, CountryDetailView,
                    GenreViewSet, MovieListView, MovieDetailView,
                    RatingViewSet, FavoriteViewSet, FavoriteMovieViewSet, HistoryViewSet,
                    ActorListAPIView, ActorDetailAPIView)


router = DefaultRouter()
router.register(f'users',UserProfileViewSet, basename = 'users')
router.register(f'Genre', GenreViewSet, basename = 'Genres')
router.register(f'Rating', RatingViewSet, basename = 'Rating')
router.register(f'Favorite', FavoriteViewSet, basename = 'Favorite')
router.register(f'Favorite_item', FavoriteViewSet, basename = 'Fav_item')
router.register(f'History', HistoryViewSet, basename = 'History')

urlpatterns = [
    path('', include(router.urls)),
    path('movie/', MovieListView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailView.as_view(), name='movie_detail'),
    path('country/', CountryListView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailView.as_view(), name='country_detail'),
    path('directors/', DirectorListAPIView.as_view(), name='director_list'),
    path('directors/<int:pk>/', DirectorDetailAPIView.as_view(), name='director_detail'),
    path('actors/', ActorListAPIView.as_view(), name='actor_list'),
    path('actors/<int:pk>/', ActorDetailAPIView.as_view(), name='actor_detail')
]