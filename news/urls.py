from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<slug:slug>/', views.category_articles, name='category_articles'),
    path('article/<int:article_id>/', views.article_detail, name='article_detail'),
    path('create/', views.create_article, name='create_article'),
    path('article/<int:article_id>/edit/', views.edit_article, name='edit_article'),
    path('like/article/<int:article_id>/', views.like_article, name='like_article'),
    path('like/comment/<int:comment_id>/', views.like_comment, name='like_comment'),
    path('dashboard/edit-profile/', views.edit_profile, name='edit_profile'),
    path('dashboard/', views.author_dashboard, name='author_dashboard'),
    path('article/<int:article_id>/delete/', views.delete_article, name='delete_article'),
]