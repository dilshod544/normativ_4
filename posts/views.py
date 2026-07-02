from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token as AuthToken
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.views import APIView , Response

from .models import Post
from .serializers import PostSerializer

class PostListCreateApi(generics.ListCreateAPIView):
    queryset =Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class PostDetailApiView(generics.RetrieveAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CustomTokenObtainView(APIView):
    permission_classes = []

    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)

        if user is not None:
            token, created = AuthToken.objects.get_or_create(user=user)
            return Response({'token': token.key})

        return Response({'detail': 'Unable to log in with provided credentials.'}, status=400)



