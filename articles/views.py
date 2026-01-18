from django.shortcuts import render

from articles.models import Article


def articles_list(request):
    template = 'articles/news.html'
    # Оптимизация: prefetch_related загружает все теги за один запрос
    articles = Article.objects.prefetch_related('scopes__tag').order_by('-published_at')
    context = {'object_list': articles}

    return render(request, template, context)
