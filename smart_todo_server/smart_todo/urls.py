"""
URL configuration for smart_todo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from todo import views

# Create a router and register our ViewSets with it.
router = DefaultRouter()
router.register(r'tasks', views.TasksViewSet, basename='task')
router.register(r'context-entries', views.ContextEntriesViewSet, basename='context-entry')
router.register(r'categories', views.CategoriesViewSet, basename='category')
router.register(r'preferences', views.UserPreferencesViewSet, basename='preference')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/ai/', include("todo.urls")),  # Include the AI-related URLs
]
