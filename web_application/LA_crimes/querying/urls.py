from django.urls import path

from . import views

urlpatterns = [
	path('', views.main_view, name='main_view'),
	path('query/', views.query_view, name='query_view'),
	path('insert_report/', views.insert_report_view, name='insert_report_view'),
]