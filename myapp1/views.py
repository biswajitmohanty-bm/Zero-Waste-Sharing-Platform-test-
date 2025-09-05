from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from .models import Item
from .forms import ItemForm
from django.contrib.auth.models import User
# Homepage view
def homepage(request):
    categories = ['Food', 'Clothes', 'Books', 'Others']
    latest_items = Item.objects.filter(status='AVAILABLE').order_by('-created_at')[:6]
    return render(request, 'home.html', {
        'categories': categories,
        'latest_items': latest_items
    })
# Signup view
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def list_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.donated_by = request.user
            item.save()
            return redirect('home')
    else:
        form = ItemForm()

    return render(request, 'list.html', {'form': form})

from django.db.models import Q
from django.shortcuts import render
from .models import Item  

def category_items(request, category):
    items = Item.objects.filter(category=category)
    return render(request, 'catogory.html', {
        'items': items,
        'category': category
    })

from .models import Item, Request
from .forms import RequestForm  
from django.contrib import messages

def request_item(request, item_id):
    item = get_object_or_404(Item, id=item_id)

    if request.method == 'POST':
        form = RequestForm(request.POST)
        if form.is_valid():
            new_request = form.save(commit=False)
            new_request.item = item
            new_request.save()
            messages.success(request, "Request submitted successfully!")
            return redirect('home')
    else:
        form = RequestForm()

    return render(request, 'request_item.html', {
        'form': form,
        'item': item
    })

def item_detail(request, item_id):
    item = get_object_or_404(Item, id=item_id)
    return render(request, 'item_detail.html', {'item': item})

from django.contrib.auth import authenticate, login as auth_login

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user) 
            return redirect('home')  
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')
from django.contrib.auth import logout as auth_logout

def user_logout(request):
    auth_logout(request)  
    return redirect('login')

from django.contrib.auth.models import User
from django.db.models import Count
from django.shortcuts import render

from .models import Item  

def leaderboard_view(request):
    donors = User.objects.annotate(item_count=Count('item')).filter(item_count__gt=0).order_by('-item_count')
    return render(request, 'leaderboard.html', {'donors': donors})

from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})
