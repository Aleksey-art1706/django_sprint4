from django.db.models import Count, QuerySet
from django.utils import timezone

class PostQuerySet(QuerySet):
    def annotate_comment_count(self):
        return (
            self.select_related('category', 'author', 'location')
            .annotate(comment_count=Count('comments'))
            .order_by('-pub_date')
        )

    def filter_published(self):
        return self.filter(
            is_published=True,
            category__is_published=True,
            pub_date__lte=timezone.now()
        )

def annotate_posts_comment_count(posts):
    return posts.annotate(comment_count=Count('comments')).order_by('-pub_date')

def filter_published_posts(posts):
    return posts.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now()
    )