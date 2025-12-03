from django.urls import path
from . import views
app_name = 'blog'

urlpatterns = [
    path('', views.home, name="home"),
    path('post/<int:pk>/', views.post_detail, name="post-detail"),
    path('post/create/', views.post_create, name="post-create"),
    path('post/<int:pk>/update/', views.post_update, name="post-update"),
    path('post/<int:pk>/delete/', views.post_delete, name="post-delete"),
    path('register/', views.register_view, name="register"),
    path('login/', views.login_view, name="login"),
    path('logout/', views.logout_view, name="logout"),
]
