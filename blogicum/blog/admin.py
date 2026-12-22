from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from core.constants import POSTS_BY_PAGE

from .models import Category, Comment, Location, Post, User

admin.site.unregister(User)


@admin.action(description='Скрыть выбранные записи')
def make_unpublished(modeladmin, request, queryset):
    queryset.update(is_published=False)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_per_page = POSTS_BY_PAGE
    list_display = ('id', 'username', 'email', 'first_name',
                    'last_name', 'posts_count')
    search_fields = ('username', 'email')
    list_filter = ('username', 'email')
    list_display_links = ('username', 'id')
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Личная информация', {'fields': ('first_name', 'last_name')})
    )

    @admin.display(description='Постов у пользователя')
    def posts_count(self, obj):
        return obj.posts.count()


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_per_page = POSTS_BY_PAGE
    actions = (make_unpublished,)
    search_fields = ('text', )
    list_display = ('id', 'title', 'author', 'text', 'category',
                    'pub_date', 'location', 'is_published', 'created_at')
    list_display_links = ('title',)
    list_editable = ('category', 'is_published', 'location')
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_per_page = POSTS_BY_PAGE
    actions = (make_unpublished,)
    search_fields = ('title', )
    list_display = ('pk', 'title', 'description', 'slug',
                    'is_published', 'created_at')
    list_editable = ('slug', 'is_published')
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_per_page = POSTS_BY_PAGE
    actions = (make_unpublished,)
    search_fields = ('name', )
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published', )
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_per_page = POSTS_BY_PAGE
    search_fields = ('text', 'author__username', 'post__title')
    list_display = ('id', 'post', 'author', 'text', 'created_at')
    list_display_links = ('id', 'text')
    list_filter = ('created_at',)
    empty_value_display = '-пусто-'


admin.site.unregister(Group)
