from django.urls import path

from . import query_view

urlpatterns = [
    # path("", views.index, name="index"),
    path('query/', query_view.query_view, name='query_view'),
]