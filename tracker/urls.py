from django.urls import path
#from tracker.templates.tracker import views
from . import views

urlpatterns = [
    path('', views.workout_list, name='workout_list'),
    path('add/', views.add_workout, name='add_workout'),
]