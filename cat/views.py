from django.shortcuts import render, redirect
from .cat_logic import Cat


def index(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        if name:
            cat = Cat(name)
            request.session['cat'] = cat.to_dict()
            return redirect('cat_stats')
    return render(request, 'cat/index.html')


def cat_stats(request):
    cat_data = request.session.get('cat')
    if not cat_data:
        return redirect('index')

    cat = Cat.from_dict(cat_data)

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'feed':
            cat.feed()
        elif action == 'play':
            cat.play()
        elif action == 'sleep':
            cat.sleep()
        request.session['cat'] = cat.to_dict()
        return redirect('cat_stats')

    return render(request, 'cat/cat_stats.html', {'cat': cat})
