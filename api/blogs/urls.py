from django.urls import path
from .views import (
    BlogListCreateView,
    BlogDetailView,
    CommentListCreateView,
    CommentDetailView,
    AlbumListCreateView,
    AlbumDetailView,
    TrackListCreateView,
    TrackDetailView,
)

urlpatterns = [

    # Blog
    path(
        "blogs/",
        BlogListCreateView.as_view(),
        name="blog-list"
    ),

    path(
        "blogs/<int:pk>/",
        BlogDetailView.as_view(),
        name="blog-detail"
    ),

    # Comment
    path(
        "comments/",
        CommentListCreateView.as_view(),
        name="comment-list"
    ),

    path(
        "comments/<int:pk>/",
        CommentDetailView.as_view(),
        name="comment-detail"
    ),

    # Album
    path(
        "albums/",
        AlbumListCreateView.as_view(),
        name="album-list"
    ),

    path(
        "albums/<int:pk>/",
        AlbumDetailView.as_view(),
        name="album-detail"
    ),

    # Track
    path(
        "tracks/",
        TrackListCreateView.as_view(),
        name="track-list"
    ),

    path(
        "tracks/<int:pk>/",
        TrackDetailView.as_view(),
        name="track-detail"
    ),
]