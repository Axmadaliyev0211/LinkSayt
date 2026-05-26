from django.shortcuts import render,redirect

from .models import LinkBio


def all_links(request):
    links = LinkBio.objects.filter(is_active=True).order_by('order')
    context = {
        'links': links
    }
    return render(request, 'base.html', context)