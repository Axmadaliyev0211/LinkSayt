from django.urls import path
from .views import all_links

urlpatterns = [
    path('', all_links, name='all_links'),
]