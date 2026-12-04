# blog/views/intro.py

from django.shortcuts import render


def intro(request):
    return render(
        request,
        'intro.html',
        {'page_title': 'Sobre o Site'}
        )

def about_owner(request):
    return render(
        request,
        'about_owner.html',
        {'page_title': 'Sobre o Autor'}
    )


def privacy(request):
    return render(
        request,
        'privacy.html',
        {'page_title': 'Políticas de Privacidade'}
    )
