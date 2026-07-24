from django.urls import path
from . import views

urlpatterns = [

    # Authentication
    path("login/", views.login_user, name="login"),
    path("logout/", views.logout_user, name="logout"),

    # Course APIs
    path("courses/", views.course_list, name="course-list"),
    path("courses/<int:pk>/", views.course_detail, name="course-detail"),

    # Student APIs
    path("students/", views.student_list, name="student-list"),
    path("students/<int:pk>/", views.student_detail, name="student-detail"),

    # Search
    path("students/search/", views.search_student, name="student-search"),
]