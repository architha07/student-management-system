from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.courses, name='courses'),
    path('assignments/', views.assignments, name='assignments'),
    path('submit/', views.submit_assignment, name='submit'),
    path('grades/', views.view_grades, name='grades'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]