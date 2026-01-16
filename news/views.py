from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Article, Category, Comment, Profile
from .forms import ArticleForm, ProfileForm
from accounts.forms import NewsletterSignupForm  # ✅ import the form from accounts app

def home(request):
    articles_list = Article.objects.all().order_by('-published_date')
    paginator = Paginator(articles_list, 4)  # Load 4 articles per page
    page_number = int(request.GET.get("page", 1))
    form = NewsletterSignupForm()
    articles = paginator.get_page(page_number)

    # Check if the page number is greater than total pages
    if page_number > paginator.num_pages:
        return JsonResponse({"articles": [], "has_next": False})

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':  
        articles_data = [
            {
                'id': article.id,
                'title': article.title,
                'slug': article.slug,
                'content': article.content[:150] + '...',  # Show excerpt
                'image_url': article.image.url if article.image else '',
                'published_date': article.published_date.strftime('%b %d, %Y')
            }
            for article in articles
        ]
        return JsonResponse({'articles': articles_data, 'has_next': articles.has_next()})

    categories = Category.objects.all()
    return render(request, 'news/home.html', {'articles': articles, 'categories': categories, 'newsletter_form': form})

def category_articles(request, slug):
    category = get_object_or_404(Category, slug=slug)
    articles = category.articles.all()
    return render(request, 'news/category_articles.html', {'category': category, 'articles': articles})

def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    categories = Category.objects.all()
    comments = article.comments.all()

     # Free articles are always accessible
    if article.subscription_plan and article.subscription_plan.name != "Free Plan":
        user_subscription = UserSubscription.objects.filter(user=request.user).first()
        if not user_subscription or user_subscription.plan.id != article.subscription_plan.id:
            return render(request, "subscriptions/subscribe_prompt.html", {"article": article})

    return render(request, 'news/article_detail.html', {'article': article, 'comments': comments, 'categories': categories})

@login_required
def create_article(request):
    if request.method == 'POST':
        form =ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user # Set the author 
            article.save()
            return redirect('home')
    else:
        form = ArticleForm()

    return render(request, 'news/create_article.html', {'form': form})

@login_required
def edit_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    # Ensure only the author can edit their own article
    if request.user != article.author:
        return redirect('home')  # Redirect to home if not the owner

    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_detail', article_id=article.id)
    else:
        form = ArticleForm(instance=article)

    return render(request, 'news/edit_article.html', {'form': form, 'article': article})

@login_required
def like_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    if request.user in article.likes.all():
        article.likes.remove(request.user)
        liked = False
    else:
        article.likes.add(request.user)
        liked = True
    return JsonResponse({'liked': liked, 'total_likes': article.total_likes()})

@login_required
def like_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if request.user in comment.likes.all():
        comment.likes.remove(request.user)
        liked = False
    else:
        comment.likes.add(request.user)
        liked = True
    return JsonResponse({'liked': liked, 'total_likes': comment.total_likes()})

@login_required
def author_dashboard(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    articles = Article.objects.filter(author=request.user)

    return render(request, 'news/author_dashboard.html', {
        'profile': profile,
        'articles': articles
    })

@login_required
def edit_profile(request):
    profile = Profile.objects.get(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('author_dashboard')

    else:
        form = ProfileForm(instance=profile)

    return render(request, 'news/edit_profile.html', {'form': form})

@login_required
def delete_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    
    # Ensure only the author can delete the article
    if request.user == article.author:
        article.delete()
        return redirect('author_dashboard')  # Redirect back to the dashboard

    return redirect('home')  # Redirect if the user is not allowed


