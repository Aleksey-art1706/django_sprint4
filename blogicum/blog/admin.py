from django.contrib import admin
from .models import Category, Comment, Location, Post

admin.site.empty_value_display = 'Не задано'

class PostInline(admin.TabularInline):
    model = Post
    extra = 0

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = (PostInline,)
    list_display = ('title', 'is_published', 'slug')
    list_editable = ('is_published', 'slug')

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'pub_date', 'author', 'category', 'is_published'
    )
    list_editable = ('is_published', 'category', 'pub_date')
    search_fields = ('title', 'text')
    list_filter = ('category', 'is_published')

admin.site.register(Location)
admin.site.register(Comment)