from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token

from .models import Student, Course
from .serializers import StudentSerializer, CourseSerializer


#########################################################
# LOGIN API
#########################################################

@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):

    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if user:

        token, created = Token.objects.get_or_create(user=user)

        return Response({

            "message": "Login Successful",

            "token": token.key,

            "username": user.username

        }, status=status.HTTP_200_OK)

    return Response({

        "error": "Invalid Username or Password"

    }, status=status.HTTP_401_UNAUTHORIZED)


#########################################################
# LOGOUT API
#########################################################

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def logout_user(request):

    request.user.auth_token.delete()

    return Response({

        "message": "Logout Successful"

    }, status=status.HTTP_200_OK)


#########################################################
# COURSE LIST & CREATE
#########################################################

@api_view(['GET', 'POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def course_list(request):

    if request.method == 'GET':

        courses = Course.objects.all()

        serializer = CourseSerializer(courses, many=True)

        return Response(serializer.data)

    elif request.method == 'POST':

        serializer = CourseSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#########################################################
# COURSE DETAIL
#########################################################

@api_view(['GET', 'PUT', 'DELETE'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def course_detail(request, pk):

    try:
        course = Course.objects.get(pk=pk)

    except Course.DoesNotExist:

        return Response({

            "error": "Course Not Found"

        }, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":

        serializer = CourseSerializer(course)

        return Response(serializer.data)

    elif request.method == "PUT":

        serializer = CourseSerializer(course, data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)

    elif request.method == "DELETE":

        course.delete()

        return Response({

            "message": "Course Deleted Successfully"

        }, status=status.HTTP_204_NO_CONTENT)


#########################################################
# STUDENT LIST & CREATE
#########################################################

@api_view(['GET', 'POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def student_list(request):

    if request.method == "GET":

        students = Student.objects.all()

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)

    elif request.method == "POST":

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors)


#########################################################
# STUDENT DETAIL
#########################################################

@api_view(['GET', 'PUT', 'DELETE'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def student_detail(request, pk):

    try:

        student = Student.objects.get(pk=pk)

    except Student.DoesNotExist:

        return Response({

            "error": "Student Not Found"

        }, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":

        serializer = StudentSerializer(student)

        return Response(serializer.data)

    elif request.method == "PUT":

        serializer = StudentSerializer(student, data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)

    elif request.method == "DELETE":

        student.delete()

        return Response({

            "message": "Student Deleted Successfully"

        }, status=status.HTTP_204_NO_CONTENT)


#########################################################
# SEARCH STUDENT
#########################################################

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def search_student(request):

    keyword = request.GET.get("name", "")

    students = Student.objects.filter(first_name__icontains=keyword)

    serializer = StudentSerializer(students, many=True)

    return Response(serializer.data)