from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, UserViewSet, ModelViewSet, AuthorViewSet
# почитать как работают роутеры