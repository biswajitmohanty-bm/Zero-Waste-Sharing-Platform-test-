from django.urls import path
from .views import*
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
urlpatterns = [
    path('', views.homepage, name='home'),
    path('homepage/', views.homepage, name='homepage'),
    path('list-item/', views.list_item, name='list_item'),
    path('category/<str:category>/', views.category_items, name='category_items'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('request/<int:item_id>/', views.request_item, name='request_item'),
    path('list-item/', login_required(views.list_item), name='list_item'),
    path('item/<int:item_id>/', views.item_detail, name='item_detail'),
    path('leaderboard/', views.leaderboard_view, name='leaderboard'),
    path('register/', register_view, name='register'),

]
