from django.urls import path,re_path
from . import views, views_api
from rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView

urlpatterns = [
    # HTML Views
    path('', views.home, name='home'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('my-posts/', views.my_posts, name='my_posts'),
    path('create-post/', views.create_post, name='create_post'),
    path('edit-post/<int:pk>/', views.edit_post, name='edit_post'),
    path('delete-post/<int:pk>/', views.delete_post, name='delete_post'),
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path("*/",views.not_found,name="not_found"),
    

    path('api/posts/', views_api.BlogPostListCreateView.as_view(), name='blogpost-list-create'),
    path('api/posts/<int:pk>/', views_api.BlogPostRetrieveUpdateDestroyView.as_view(), name='blogpost-detail'),

    re_path(r'^.*$', views.not_found),

]
