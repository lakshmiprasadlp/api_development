from django.contrib.auth import authenticate
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token

from .models import Department, Employee
from .serializers import DepartmentSerializer, EmployeeSerializer


# ===========================
# Login API
# ===========================

class LoginAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            token, created = Token.objects.get_or_create(user=user)

            return Response({

                "message": "Login Successful",

                "token": token.key,

                "username": user.username

            })

        return Response({

            "error": "Invalid Credentials"

        }, status=status.HTTP_401_UNAUTHORIZED)


# ===========================
# Logout API
# ===========================

class LogoutAPIView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):

        request.user.auth_token.delete()

        return Response({

            "message": "Logout Successful"

        })


# ===========================
# Department APIs
# ===========================

class DepartmentListCreateView(generics.ListCreateAPIView):

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]


class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]


# ===========================
# Employee APIs
# ===========================

class EmployeeListCreateView(generics.ListCreateAPIView):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]


class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]


# ===========================
# Search Employee
# ===========================

class EmployeeSearchView(generics.ListAPIView):

    serializer_class = EmployeeSerializer

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        keyword = self.request.GET.get("name", "")

        return Employee.objects.filter(first_name__icontains=keyword)