from django.contrib import admin

from .models import Blog, Comment, Album, Track


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "blog_title",
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "blog",
        "comment",
    )


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "album_name",
        "artist",
    )


@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "album",
        "order",
        "title",
        "duration",
    )