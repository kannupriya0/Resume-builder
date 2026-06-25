from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Resume
    path('resume/create/', views.resume_create, name='resume_create'),
    path('resume/<int:pk>/edit/', views.resume_edit, name='resume_edit'),
    path('resume/<int:pk>/delete/', views.resume_delete, name='resume_delete'),
    path('resume/<int:pk>/preview/', views.resume_preview, name='resume_preview'),
    path('resume/<int:pk>/pdf/', views.resume_pdf, name='resume_pdf'),

    # Education
    path('resume/<int:resume_pk>/education/add/', views.education_add, name='education_add'),
    path('education/<int:pk>/delete/', views.education_delete, name='education_delete'),

    # Experience
    path('resume/<int:resume_pk>/experience/add/', views.experience_add, name='experience_add'),
    path('experience/<int:pk>/delete/', views.experience_delete, name='experience_delete'),

    # Skills
    path('resume/<int:resume_pk>/skill/add/', views.skill_add, name='skill_add'),
    path('skill/<int:pk>/delete/', views.skill_delete, name='skill_delete'),
]
