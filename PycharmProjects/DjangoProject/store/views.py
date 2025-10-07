from rest_framework.response import Response
from store.models import Book
from rest_framework.views import APIView
from store.serializers import BookSerializer


class BookList(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

