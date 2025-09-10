from django.contrib.auth import get_user_model
from rest_framework import generics
from .serializers import RegisterSerializer
from .models import Post, Comment, UserProfile
from .serializers import CommentSerializer
from rest_framework import viewsets
from blogApp import serializers
from rest_framework import permissions
from blogApp.permissions import IsOwnerOrReadOnly
from blogApp.tasks import send_welcome_email, mailer, uploader
from blogApp.signals import post_created_signal
from django.http import HttpResponse

User = get_user_model()


# Create your views here.
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()  # Tells what data to fetch
    serializer_class = RegisterSerializer  # Tells how to convert model to JSON

    def perform_create(self, serializer):
        user = serializer.save()
        # Send email asynchronously
        send_welcome_email.delay(user.email)


class PostList(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = serializers.PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        post = serializer.save(owner=self.request.user)
        post_created_signal.send(
            sender=self.__class__, user=self.request.user, post=post
        )


class PostDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = serializers.PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class UserProfileView(generics.ListAPIView):
    serializer_class = serializers.UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserProfile.objects.filter(user=self.request.user)


def mail_queue_view(request):
    mailer.delay()
    return HttpResponse("[MAIL QUEUE] Sending emails")


def upload_queue_view(request):
    uploader.delay()
    return HttpResponse("[UPLOAD QUEUE] Uploading files")
