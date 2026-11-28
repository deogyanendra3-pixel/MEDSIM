"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from accounts.views import dashboard, register, logout_view
from cases.views import case_library, case_detail
from statistics_lab.views import statistics_lab, calculator_api
from simulation.views import simulation_room

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='home'),
    path('dashboard/', dashboard, name='dashboard'),
    path('register/', register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', logout_view, name='logout'),
    path('cases/', case_library, name='case_library'),
    path('cases/<slug:slug>/', case_detail, name='case_detail'),
    path('statistics/', statistics_lab, name='statistics_lab'),
    path('statistics/calculate/<str:kind>/', calculator_api, name='calculator_api'),
    path('simulation/<slug:slug>/', simulation_room, name='simulation_room'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
