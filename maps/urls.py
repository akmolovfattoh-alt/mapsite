from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/reviews/", views.reviews_list, name="reviews_list"),
    path("api/reviews/add/", views.review_add, name="review_add"),
]
