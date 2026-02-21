from rest_framework import generics, status, viewsets, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import *
from .serializers import *

class RegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer

class UserProfileViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = UserSimpleSerializer
    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)



class FollowAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        following_id = request.data.get('following_id')
        following = UserProfile.objects.get(id=following_id)
        follow, created = Follow.objects.get_or_create(follower=request.user, following=following)
        if not created:
            follow.delete()
            return Response({'status': 'unfollowed'}, status=status.HTTP_204_NO_CONTENT)
        return Response({'status': 'followed'}, status=status.HTTP_201_CREATED)

# --- Posts ---
class PostListAPIView(generics.ListCreateAPIView):
    queryset = Post.objects.all().order_by('-created_date')
    serializer_class = PostListSerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.user)

class PostDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostDetailSerializer

# --- Interaction (Likes & Comments) ---
class PostLikeAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        post = Post.objects.get(pk=pk)
        like_obj, created = PostLike.objects.get_or_create(user=request.user, post=post)
        if not created:
            like_obj.delete()
            return Response({'status': 'unliked'})
        like_obj.like = True
        like_obj.save()
        return Response({'status': 'liked'})

class CommentListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer

    def get_queryset(self):
        return Comment.objects.filter(post_id=self.kwargs['post_id'])

    def perform_create(self, serializer):
        post = Post.objects.get(id=self.kwargs['post_id'])
        serializer.save(user=self.request.user, post=post)

class FavoriteViewSet(viewsets.ModelViewSet):
    serializer_class = FavoriteItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        favorite_folder, _ = Favorite.objects.get_or_create(user=self.request.user)
        return FavoriteItem.objects.filter(favorite=favorite_folder)

    def perform_create(self, serializer):
        favorite_folder, _ = Favorite.objects.get_or_create(user=self.request.user)
        serializer.save(favorite=favorite_folder)