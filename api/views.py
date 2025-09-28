from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer

@api_view(["GET"])
def ping(request):
    return Response({"message": "pong"})

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by("id")
    serializer_class = BookSerializer
