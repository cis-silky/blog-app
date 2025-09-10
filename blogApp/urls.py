from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, PostList, PostDetail, CommentViewSet, UserProfileView, mail_queue_view, upload_queue_view
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("comments", CommentViewSet, basename="comment")

urlpatterns = [
    path("", include(router.urls)),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("register/", RegisterView.as_view(), name="register"),
    path("posts/", PostList.as_view()),
    path("posts/<int:pk>/", PostDetail.as_view()),
    path("profile/", UserProfileView.as_view(), name="profile"),
    path("send-mails/", mail_queue_view, name="mail-queue"),
    path("upload-files/", upload_queue_view, name="upload-queue"),
]
