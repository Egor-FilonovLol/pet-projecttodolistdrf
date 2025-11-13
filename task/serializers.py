from rest_framework import serializers
from .models import Task, Author
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['id', 'first_name', 'username', 'last_name', 'email']


class AuthorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Author
        fields = '__all__'


class TaskSerializer(serializers.ModelSerializer): # исправить поля


    class Meta:
        model = Task
        fields = '__all__'
