from rest_framework.views import APIView
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import mixins

from app.users.models import User
from app.users.serializers import UserSerializer, RegisterSerializer, UpdateProfileSerializer

class UserAPIList(viewsets.GenericViewSet, 
                  mixins.ListModelMixin):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UserRegisterAPI(viewsets.GenericViewSet, 
                      mixins.CreateModelMixin):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class UpdateProfileAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def put(self, request):
        serializer, valid = self.ubdate(request.user, request.data)
        if valid:
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request):
        serializer, valid = self.ubdate(request.user, request.data, partial=True)
        if valid:
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)