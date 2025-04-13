from django.contrib import admin

from .models import Article, Category, Comment, Profile
from ckeditor.widgets import CKEditorWidget
from django.db import models
from accounts.models import SubscriptionPlan

class ArticleAdmin(admin.ModelAdmin):
    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget()},  # Enable CKEditor
    }
    list_display = ("title", "author", "published_date", "subscription_plan")
    list_filter = ("subscription_plan",)

admin.site.register(Article, ArticleAdmin)
admin.site.register(Category)
admin.site.register(Comment)
admin.site.register(Profile)
admin.site.register(SubscriptionPlan)
