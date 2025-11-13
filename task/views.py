from rest_framework.viewsets import ModelViewSet
from .serializers import TaskSerializer, UserSerializer, AuthorSerializer
from .models import Task, Author, User
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
from .pagination import PaginationTask
from .permissions import PermissionTask, PermissionAuthor, PermissionUser
user = get_user_model()


class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    pagination_class = PaginationTask
    permission_classes = PermissionTask

    def get_queryset(self):  # только автор видит таски
        return Task.objects.filter(author=self.request.user.author)


class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = PermissionAuthor


class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = PermissionUser  # подумать какие пермишины должны быть у юзера
