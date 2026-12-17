from django.shortcuts import render
from empLeave.serializers import UserSerializer,LeaveRequestSerializer
from empLeave.models import User,LeaveRequest
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions
from rest_framework import status,response
# Create your views here.

class RegisterUserView(CreateAPIView):
    serializer_class=UserSerializer
    def perform_create(self, serializer):
        return User.objects.create_user(**serializer.validated_data)

class LeaveRequestCreateView(CreateAPIView,ListAPIView):
    serializer_class=LeaveRequestSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def perform_create(self, serializer):

        return LeaveRequest.objects.create(**serializer.validated_data,emp_id=self.request.user)

    

    def get_queryset(self):
        return LeaveRequest.objects.filter(id=self.request.user)

class RetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    serializer_class=LeaveRequestSerializer
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def get_queryset(self):
        return LeaveRequest.objects.filter(id=self.kwargs.get("pk"))