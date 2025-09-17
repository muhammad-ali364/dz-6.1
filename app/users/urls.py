from django.urls import path
from rest_framework.routers import DefaultRouter
from app.users.views import UserAPIList, UserRegisterAPI, UpdateProfileAPIView

router = DefaultRouter()
router.register("list-user", UserAPIList, basename="list-user")
router.register("register-user", UserRegisterAPI, basename="register-user")

urlpatterns = [
    path("profile/update/", UpdateProfileAPIView.as_view(), name="profile-update"),
]

urlpatterns += router.urls
