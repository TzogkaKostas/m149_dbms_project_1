from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    # ex: /querying/5/
    path("<int:area_id>/", views.area, name="area"),
    # ex: /querying/5/results/
    # path("<int:area_id>/results/", views.results, name="results"),
]