from rest_framework import Serializers
from .models import Book

class BookSerializer(Serializers.ModelSerializer):
    