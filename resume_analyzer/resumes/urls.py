from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("upload/", views.upload, name="upload"),
    path("resume/<int:pk>/", views.analysis, name="analysis"),
    path("resume/<int:pk>/jobs/", views.recommendations, name="recommendations"),
    path("resume/<int:pk>/refresh/", views.refresh, name="refresh"),
    path("resume/<int:pk>/delete/", views.delete, name="delete"),
    path("statistics/", views.statistics, name="statistics"),
]
