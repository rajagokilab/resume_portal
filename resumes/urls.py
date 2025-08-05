from django.urls import path
from . import views

urlpatterns = [
    path('', views.resume_list, name='resume_list'),
    path('submit/', views.submit_resume, name='submit_resume'),
]
