from django.urls import path

from .views import (
    LoginAPIView,
    LogoutAPIView,
    DepartmentListCreateView,
    DepartmentDetailView,
    EmployeeListCreateView,
    EmployeeDetailView,
    EmployeeSearchView,
)

urlpatterns = [

    # Authentication
    path("login/", LoginAPIView.as_view(), name="login"),

    path("logout/", LogoutAPIView.as_view(), name="logout"),

    # Department

    path(
        "departments/",
        DepartmentListCreateView.as_view(),
        name="department-list"
    ),

    path(
        "departments/<int:pk>/",
        DepartmentDetailView.as_view(),
        name="department-detail"
    ),

    # Employee

    path(
        "employees/",
        EmployeeListCreateView.as_view(),
        name="employee-list"
    ),

    path(
        "employees/<int:pk>/",
        EmployeeDetailView.as_view(),
        name="employee-detail"
    ),

    path(
        "employees/search/",
        EmployeeSearchView.as_view(),
        name="employee-search"
    ),
]