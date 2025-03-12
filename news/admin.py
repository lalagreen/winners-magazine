from django.contrib import admin

from .models import Article, Category, Comment, Profile
from ckeditor.widgets import CKEditorWidget
from django.db import models

class ArticleAdmin(admin.ModelAdmin):
    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget()},  # Enable CKEditor
    }

admin.site.register(Article)
admin.site.register(Category)
admin.site.register(Comment)
admin.site.register(Profile)
